from datetime import datetime

parking_lot = []

while True:
    print("\n" + "=" * 50)
    print("      SMART PARKING MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Check-in xe")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát")
    print("=" * 50)

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("ERR-01: Lựa chọn phải là số nguyên.")
        continue

    choice = int(choice)

    if choice == 1:
        print("\n===== CHECK-IN XE =====")
        plate = input("Nhập biển số xe: ").strip()
        if plate == "":
            print("ERR-02: Biển số không được để trống.")
            continue

        duplicate = False

        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                duplicate = True
                break

        if duplicate:
            print("ERR-03: Biển số đã tồn tại trong bãi xe.")
            continue

        while True:
            vehicle_type = input(
                "Nhập loại xe (1-Xe máy | 2-Ô tô): "
            ).strip()

            if not vehicle_type.isdigit():
                print("ERR-01: Loại xe phải là số.")
                continue

            vehicle_type = int(vehicle_type)

            if vehicle_type == 1 or vehicle_type == 2:
                break

            print("ERR-05: Loại xe chỉ được nhập 1 hoặc 2.")

        while True:
            entry_time = input("Nhập giờ vào (0-23): ").strip()

            if entry_time == "":
                print("ERR-02: Giờ vào không được để trống.")
                continue

            if not entry_time.isdigit():
                print("ERR-01: Giờ vào phải là số.")
                continue

            entry_time = int(entry_time)

            if 0 <= entry_time <= 23:
                break

            print("ERR-06: Giờ vào phải từ 0 đến 23.")

        vehicle = {
            "id": len(parking_lot) + 1,
            "plate": plate,
            "type": "Xe máy" if vehicle_type == 1 else "Ô tô",
            "entry_time": entry_time
        }

        parking_lot.append(vehicle)

        print("\nCHECK-IN THÀNH CÔNG")
        print(vehicle)

    # ==========================
    # BÁO CÁO TỒN KHO
    # ==========================
    elif choice == 2:
        print("\n===== DANH SÁCH XE TRONG BÃI =====")

        if len(parking_lot) == 0:
            print("ERR-07: Bãi xe hiện đang trống.")
        else:
            print("-" * 65)
            print(
                f"{'ID':<5}"
                f"{'BIỂN SỐ':<20}"
                f"{'LOẠI XE':<15}"
                f"{'GIỜ VÀO':<10}"
            )
            print("-" * 65)

            for vehicle in parking_lot:
                print(
                    f"{vehicle['id']:<5}"
                    f"{vehicle['plate']:<20}"
                    f"{vehicle['type']:<15}"
                    f"{vehicle['entry_time']:<10}"
                )

            print("-" * 65)

    # ==========================
    # TÌM KIẾM XE
    # ==========================
    elif choice == 3:
        print("\n===== TÌM KIẾM XE =====")

        plate = input("Nhập biển số cần tìm: ").strip()

        if plate == "":
            print("ERR-02: Biển số không được để trống.")
            continue

        found = False

        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                print("\nTHÔNG TIN XE:")
                print(vehicle)
                found = True
                break

        if not found:
            print("ERR-04: Không tìm thấy xe.")

    # ==========================
    # CHECK-OUT
    # ==========================
    elif choice == 4:
        print("\n===== CHECK-OUT XE =====")

        plate = input("Nhập biển số xe: ").strip()

        if plate == "":
            print("ERR-02: Biển số không được để trống.")
            continue

        found = False

        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                found = True

                while True:
                    exit_time = input("Nhập giờ ra (0-23): ").strip()

                    if exit_time == "":
                        print("ERR-02: Giờ ra không được để trống.")
                        continue

                    if not exit_time.isdigit():
                        print("ERR-01: Giờ ra phải là số.")
                        continue

                    exit_time = int(exit_time)

                    if exit_time < vehicle["entry_time"]:
                        print(
                            "ERR-08: Giờ ra phải lớn hơn hoặc bằng giờ vào."
                        )
                        continue

                    if exit_time > 23:
                        print("ERR-06: Giờ ra phải từ 0 đến 23.")
                        continue

                    break

                parking_hours = exit_time - vehicle["entry_time"]

                if vehicle["type"] == "Xe máy":
                    fee = parking_hours * 5000
                else:
                    fee = parking_hours * 10000

                print("\nCHECK-OUT THÀNH CÔNG")
                print(f"Biển số: {vehicle['plate']}")
                print(f"Loại xe: {vehicle['type']}")
                print(f"Số giờ gửi: {parking_hours}")
                print(f"Phí gửi xe: {fee:,} VNĐ")

                parking_lot.remove(vehicle)

                break

        if not found:
            print("ERR-04: Không tìm thấy xe.")

    # ==========================
    # THOÁT
    # ==========================
    elif choice == 5:
        print("Đã thoát chương trình.")
        break

    else:
        print("ERR-09: Lựa chọn không hợp lệ.")