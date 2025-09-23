import asyncio
from bleak import BleakClient, BleakScanner, BleakError
import colorama
from colorama import Fore

class HeartRateMonitor:
    HR_CHARACTERISTIC_UUID = '00002a37-0000-1000-8000-00805f9b34fb'

    def __init__(self, device_name, max_rr=1000):
        colorama.init(autoreset=True)
        self.DEFAULT_COLOR = Fore.LIGHTBLACK_EX
        self.device_name = device_name
        self.max_rr = max_rr
        self.hr_value = None
        self.rr_intervals = []
        self._address = None
        self._client = None
        self._connected_event = asyncio.Event()
        self._hr_queue = asyncio.Queue(maxsize=10)

    async def _heart_rate_handler(self, sender, data):
        flag = data[0]
        hr_16bit = flag & 0x01
        sensor_contact_supported = bool(flag & 0x06)
        sensor_contact_detected = bool(flag & 0x02)
        energy_expended_present = flag & 0x08
        rr_intervals_present = flag & 0x10

        offset = 1

        if hr_16bit:
            hr = int.from_bytes(data[offset:offset + 2], 'little')
            offset += 2
        else:
            hr = data[offset]
            offset += 1

        self.hr_value = hr
        try:
            self._hr_queue.put_nowait(hr)
        except asyncio.QueueFull:
            pass

        if energy_expended_present:
            offset += 2

        if rr_intervals_present:
            while offset + 1 < len(data):
                rr = int.from_bytes(data[offset:offset + 2], 'little') / 1024
                offset += 2
                self.rr_intervals.append(rr)
            if len(self.rr_intervals) > self.max_rr:
                self.rr_intervals = self.rr_intervals[-self.max_rr:]

        if sensor_contact_supported and not sensor_contact_detected:
            print(Fore.YELLOW + 'Контакт с кожей поддерживается, но не обнаружен' + self.DEFAULT_COLOR)

    async def _connect_and_listen(self, address):
        while True:
            try:
                print(self.DEFAULT_COLOR + f'Подключение к {address}...')
                async with BleakClient(address, timeout=30.0) as client:
                    self._client = client
                    if not client.is_connected:
                        print(Fore.RED + 'Не удалось подключиться.' + self.DEFAULT_COLOR)
                        await asyncio.sleep(5)
                        continue

                    print(Fore.GREEN + 'Успешно подключено' + self.DEFAULT_COLOR)
                    await client.start_notify(self.HR_CHARACTERISTIC_UUID, self._heart_rate_handler)
                    self._connected_event.set()

                    print(self.DEFAULT_COLOR + 'Ожидание данных от устройства... (Ctrl+C для выхода)')
                    while client.is_connected:
                        await asyncio.sleep(0.5)

                    print(Fore.RED + 'Соединение прервано, повторное подключение...' + self.DEFAULT_COLOR)
                    self._connected_event.clear()

            except BleakError as ex:
                print(Fore.RED + f'Ошибка BLE: {ex}' + self.DEFAULT_COLOR)
                await asyncio.sleep(5)
            except asyncio.CancelledError:
                print('\nПрограмма завершена пользователем.')
                break
            except Exception as ex:
                print(Fore.RED + f'Неожиданная ошибка: {ex}' + self.DEFAULT_COLOR)
                await asyncio.sleep(5)

    async def connect(self):
        print(self.DEFAULT_COLOR + 'Сканирование устройств...')
        devices = await BleakScanner.discover()
        target = None

        for d in devices:
            print(f'    {self.DEFAULT_COLOR}Найдено устройство: {Fore.GREEN}{d.name}{self.DEFAULT_COLOR} ({d.address})')
            if d.name == self.device_name:
                target = d
                break

        if not target:
            print(Fore.RED + f'Устройство с именем {self.device_name} не найдено.' + self.DEFAULT_COLOR)
            return False

        self._address = target.address
        self._task = asyncio.create_task(self._connect_and_listen(self._address))
        await self._connected_event.wait()
        return True

    @property
    def current_heart_rate(self):
        return self.hr_value

    @property
    def rr_intervals_list(self):
        return self.rr_intervals.copy()

    async def disconnect(self):
        if self._client and self._client.is_connected:
            await self._client.stop_notify(self.HR_CHARACTERISTIC_UUID)
            await self._client.disconnect()
        if hasattr(self, '_task'):
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass

    def __aiter__(self):
        return self

    async def __anext__(self):
        try:
            hr = await self._hr_queue.get()
            return hr
        except asyncio.CancelledError:
            raise StopAsyncIteration
