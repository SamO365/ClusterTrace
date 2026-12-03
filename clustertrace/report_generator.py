from datetime import datetime

def generate_boot_sector_report(boot_sector, examiner_name,image_path, sha_hash):
    report_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = []
    report.append("================================")
    report.append("      ClusterTrace Report")
    report.append("================================")
    report.append(f"Examiner Name: {examiner_name}")
    report.append(f"Report generated: {report_date}")
    report.append("")
    report.append("Image Details")
    report.append("--------------")
    report.append(f"Image Path: {image_path}")
    report.append(f"Image Hash: {sha_hash}")
    report.append("")
    report.append("Boot Sector Details")
    report.append("--------------")
    report.append(f"Bytes per sector: {boot_sector['bytes_per_sector']}")
    report.append(f"Sectors per cluster: {boot_sector['sectors_per_cluster']}")
    report.append(f"Reserved sectors: {boot_sector['reserved_sectors']}")
    report.append(f"Number of fats: {boot_sector['num_fats']}")
    report.append(f"Root directory cluster: {boot_sector['root_cluster']}")
    report.append(f"Total sectors: {boot_sector['total_sectors']}")

    return "\n".join(report)