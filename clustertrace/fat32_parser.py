import struct

def read_boot_sector(image_path):
    with open(image_path, "rb") as image:
        boot_sector = image.read(512)

        bytes_per_sector = struct.unpack_from("<H", boot_sector, 11)[0]
        sectors_per_cluster = boot_sector[13]
        reserved_sectors = struct.unpack_from("<H", boot_sector, 14)[0]
        num_fats = boot_sector[16]
        root_cluster = struct.unpack_from("<I", boot_sector, 44)[0]
        total_sectors = struct.unpack_from("<I", boot_sector, 32)[0]

        return {
            "bytes_per_sector": bytes_per_sector,
            "sectors_per_cluster": sectors_per_cluster,
            "reserved_sectors": reserved_sectors,
            "num_fats": num_fats,
            "root_cluster": root_cluster,
            "total_sectors": total_sectors,
        }