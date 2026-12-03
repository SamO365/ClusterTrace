print("ClusterTrace is starting\n")


from clustertrace.image_handler import validate_img_path
from clustertrace.hashing import calculate_sha256
from clustertrace.fat32_parser import read_boot_sector

def main():
    img_path = input("Enter forensic image path: ")
    validated_path = validate_img_path(img_path)

    print("File validation successful")
    print("SHA-256:", calculate_sha256(validated_path))

    boot_sector = read_boot_sector(validated_path)

    print("\nFAT32 Boot Sector")
    print("Bytes per sector", boot_sector["bytes_per_sector"])
    print("Sectors per cluster", boot_sector["sectors_per_cluster"])
    print("Reserved sectors", boot_sector["reserved_sectors"])
    print("Number of fats", boot_sector["num_fats"])
    print("Root directory cluster", boot_sector["root_cluster"])
    print("Total sectors", boot_sector["total_sectors"])



if __name__ == "__main__":
    main()