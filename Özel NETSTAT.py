import psutil
from tabulate import tabulate
import time


def get_connection_info():
    connections = psutil.net_connections(kind='inet')
    connection_list = []
    
    
    for conn in connections:
        
        remote_address = conn.raddr if conn.raddr else None
        
        try:
         
            process = psutil.Process(conn.pid)
            process_name = process.name()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            process_name = "N/A"  
    
        # Ağ trafik istatistiklerini almak
        # Bu veriler sistem genelindeki ağ verileri için, her bağlantı için değil.
        net_io = psutil.net_io_counters()
        bytes_sent = net_io.bytes_sent  # Gönderilen byte
        bytes_recv = net_io.bytes_recv  # Alınan byte
        
        # Bağlantı bilgilerini listeye ekliyoruz
        connection_list.append({
            'Protokol': 'TCP' if conn.type == 1 else 'UDP',  # 1 = TCP, 2 = UDP
            'Yerel Adres': f'{conn.laddr.ip}:{conn.laddr.port}',
            'Uzak Adres': f'{remote_address.ip}:{remote_address.port}' if remote_address else 'N/A',
            'Durum': conn.status,
            'PID': conn.pid,
            'Uygulama': process_name,
            'Gönderilen Byte (Toplam)': bytes_sent,
            'Alınan Byte (Toplam)': bytes_recv
        })
    
    # Tablo şeklinde bastırıyoruz
    return tabulate(connection_list, headers="keys", tablefmt="pretty")


# Gerçek zamanlı izleme fonksiyonu
def real_time_monitor():
    print("Gerçek Zamanlı Bağlantı İzleme Başladı...")
    try:
        while True:
            # Bağlantı bilgilerini alıyoruz ve yazdırıyoruz
            print(get_connection_info())
            time.sleep(3)  # Her 3 saniyede bir güncellemeyi yapıyoruz
            print("\n" + "-"*60 + "\n")
    except KeyboardInterrupt:
        print("\nGerçek zamanlı izleme durduruldu.")
        

# Programın ana çalıştırma noktası
if __name__ == "__main__":
    # Gerçek zamanlı izleme fonksiyonunu başlatıyoruz
    real_time_monitor()
