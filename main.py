print("ClusterTrace is starting\n")


from clustertrace.image_handler import validate_img_path
from clustertrace.hashing import calculate_sha256
from clustertrace.fat32_parser import read_boot_sector
from clustertrace.report_generator import generate_boot_sector_report

def main():
    examiner_name = input("Enter examiner name: ")
    img_path = input("Enter forensic image path: ")

    validated_path = validate_img_path(img_path)

    print("File validation successful")
    print("SHA-256:", calculate_sha256(validated_path))

    boot_sector = read_boot_sector(validated_path)
    sha_hash = calculate_sha256(validated_path)

    report = generate_boot_sector_report(
        boot_sector,
        examiner_name,
        img_path,
        sha_hash)

    print("\n" + report)

if __name__ == "__main__":
    main()