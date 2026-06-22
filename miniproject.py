from abc import ABC, abstractmethod
class BaseDevice:
    factory_name = "Rikkei Smart Factory"
    base_maintenance_cost = 1000000
    
    def __init__(self, operating_hours, device_code):
        self.__operating_hours = operating_hours
        self.device_code = device_code
        
    @property
    def operating_hours(self):
        return self.__operating_hours
    
    @staticmethod
    def validate_device_code(device_code):
        return(
            len(device_code) == 10 and device_code[0].isalpha()
        )
        
    @classmethod
    def update_maintenance_cost(cls, new_cost):
        cls.base_maintenance_cost == new_cost
        
    @abstractmethod
    def track_performance(self):
        pass
    
    @abstractmethod
    def run_diagnostic(self):
        pass
    
    def __add__(self, other):
        return self.__operating_hours + other.__operating_hours
    
    def __lt__(self, other):
        return self.__operating_hours < other.__operating_hours
    
class ThermalSensor(BaseDevice):
    def __init__(
        self,
        device_code,
        device_name,
        operating_hours=0,
        current_temperature=25,
        safety_threshold=80
    ):
        super().__init__(device_code, device_name, operating_hours)
        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold

    def track_performance(self):
        return abs(self.safety_threshold - self.current_temperature)

    def run_diagnostic(self):
        if self.current_temperature > self.safety_threshold:
            return (
                f"Nguy hiểm: Vượt ngưỡng nhiệt! "
                f"(Nhiệt độ hiện tại: {self.current_temperature}°C / "
                f"Ngưỡng an toàn: {self.safety_threshold}°C)"
            )
        return "Hệ thống nhiệt độ ổn định."

class ProductionRobot(ThermalSensor):
    def __init__(
        self,
        device_code,
        device_name,
        operating_hours=0,
        current_temperature=25,
        safety_threshold=80,
        completed_products=0
    ):
        super().__init__(
            device_code,
            device_name,
            operating_hours,
            current_temperature,
            safety_threshold
        )
        self.completed_products = completed_products

    def track_performance(self):
        return self.completed_products / 100

    def run_diagnostic(self):
        if self.completed_products > 10000:
            return (
                f"Cảnh báo bảo dưỡng! "
                f"Sản lượng hiện tại: {self.completed_products}"
            )
        return "Robot hoạt động bình thường."

class HybridSmartActuator(ProductionRobot):
    pass

class MQTTEngineGateway:
    def send(self, device):
        print("\n[Hệ thống MQTT Engine]")
        print(
            f"Dữ liệu của thiết bị "
            f"{device.device_code} đã được xuất thành công."
        )


class ERPReportGateway:
    def send(self, device):
        print("\n[Hệ thống ERP]")
        print(
            f"Dữ liệu của thiết bị "
            f"{device.device_code} đã được đồng bộ thành công."
        )


def export_telemetry_data(data_gateway, device_object):
    data_gateway.send(device_object)

devices_list = []
current_device = None

def register_device():
    global current_device

    print("\n--- ĐĂNG KÝ THIẾT BỊ IOT MỚI ---")
    print("1. Production Robot")
    print("2. Thermal Sensor")
    print("3. Hybrid Smart Actuator")

    try:
        device_type = int(input("Chọn phân loại thiết bị (1-3): "))

        code = input("Nhập mã thiết bị 10 ký tự: ")

        if not BaseDevice.validate_device_code(code):
            print(
                "[Lỗi] (ERR-IOT-01): "
                "Mã thiết bị không hợp lệ!"
            )
            return

        name = input("Nhập tên thiết bị: ")

        if device_type == 1:
            current_device = ProductionRobot(code, name)

        elif device_type == 2:
            current_device = ThermalSensor(code, name)

        elif device_type == 3:
            current_device = HybridSmartActuator(code, name)

        else:
            print("Loại thiết bị không hợp lệ.")
            return

        devices_list.append(current_device)

        print("\n[Thành công]: Đăng ký thiết bị thành công!")
        print("Tên thiết bị:", current_device.device_name)

    except ValueError:
        print("Dữ liệu không hợp lệ!")

def show_info():
    if current_device is None:
        print(
            "[Lỗi] (ERR-IOT-02): "
            "Hệ thống chưa có thiết bị."
        )
        return

    print("\n--- THÔNG TIN THIẾT BỊ ---")

    print("Loại thiết bị:", type(current_device).__name__)
    print("Nhà máy:", current_device.factory_name)
    print("Mã thiết bị:", current_device.device_code)
    print("Tên thiết bị:", current_device.device_name)
    print("Số giờ vận hành:", current_device.operating_hours)

    if hasattr(current_device, "completed_products"):
        print(
            "Sản phẩm hoàn thành:",
            current_device.completed_products
        )

    if hasattr(current_device, "current_temperature"):
        print(
            "Nhiệt độ hiện tại:",
            current_device.current_temperature
        )

    mro = [cls.__name__ for cls in type(current_device).mro()]
    print("MRO:", " -> ".join(mro))

def update_performance():
    if current_device is None:
        print("[Lỗi] Chưa có thiết bị.")
        return

    try:
        hours = float(
            input("Nhập số giờ chạy mới phát sinh: ")
        )

        if hours <= 0:
            raise ValueError

        current_device.add_operating_hours(hours)

        if hasattr(current_device, "completed_products"):
            products = int(
                input(
                    "Nhập số sản phẩm hoàn thành mới: "
                )
            )
            current_device.completed_products += products

        print("\n[Thành công]")
        print(
            "Tổng số giờ chạy:",
            current_device.operating_hours
        )

        print(
            "Chỉ số hiệu suất:",
            current_device.track_performance()
        )

    except ValueError:
        print(
            "[Lỗi] (ERR-IOT-03): "
            "Giá trị phải là số lớn hơn 0."
        )

def diagnostic():
    if current_device is None:
        print("[Lỗi] Chưa có thiết bị.")
        return

    print("\n--- TỰ CHẨN ĐOÁN ---")

    result = current_device.run_diagnostic()

    print("Kết quả:", result)

    print(
        "Chi phí bảo trì dự kiến:",
        f"{BaseDevice.base_maintenance_cost:,} VND"
    )

def compare_devices():
    if len(devices_list) < 2:
        print(
            "Cần tối thiểu 2 thiết bị để so sánh."
        )
        return

    print("\nDanh sách thiết bị:")

    for device in devices_list:
        if device != current_device:
            print(
                f"{device.device_code} - "
                f"{device.device_name} - "
                f"{device.operating_hours} giờ"
            )

    code = input(
        "Nhập mã thiết bị cần so sánh: "
    )

    other = None

    for device in devices_list:
        if device.device_code == code:
            other = device
            break

    if other is None:
        print("Không tìm thấy thiết bị.")
        return

    if current_device < other:
        print(
            "\n[Kết quả __lt__] "
            "Thiết bị hiện tại ít hao mòn hơn."
        )
    else:
        print(
            "\n[Kết quả __lt__] "
            "Thiết bị hiện tại hao mòn nhiều hơn hoặc bằng."
        )

    print(
        "[Kết quả __add__] Tổng giờ vận hành:",
        current_device + other
    )

def export_data():
    if current_device is None:
        print("Chưa có thiết bị.")
        return

    print("\n1. MQTT")
    print("2. ERP")

    choice = input(
        "Chọn cổng kết nối (1-2): "
    )

    if choice == "1":
        gateway = MQTTEngineGateway()

    elif choice == "2":
        gateway = ERPReportGateway()

    else:
        print("Lựa chọn không hợp lệ.")
        return

    export_telemetry_data(
        gateway,
        current_device
    )

    print("Duck Typing thành công!")

def main():
    while True:
        print("\n========== MENU ==========")
        print("1. Đăng ký thiết bị")
        print("2. Xem thông tin thiết bị")
        print("3. Cập nhật hiệu suất")
        print("4. Tự chẩn đoán")
        print("5. Operator Overloading")
        print("6. Duck Typing Export")
        print("7. Thoát")

        choice = input(
            "Chọn chức năng (1-7): "
        )

        match choice:
            case "1":
                register_device()

            case "2":
                show_info()

            case "3":
                update_performance()

            case "4":
                diagnostic()

            case "5":
                compare_devices()

            case "6":
                export_data()

            case "7":
                print(
                    "\nCảm ơn bạn đã sử dụng hệ thống!"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ."
                )

main()