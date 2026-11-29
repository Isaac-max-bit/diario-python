
import subprocess
import re
import csv
import time

from pathlib import Path
from datetime import datetime
from collections import Counter

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich import box

    RICH = True

except ImportError:
    RICH = False

    class Console:
        def clear(self):
            pass

        def print(self, *values, **kwargs):
            print(*values)

    class Table:
        def __init__(self, title=None, **kwargs):
            self.title = title
            self.columns = []
            self.rows = []

        def add_column(self, name, **kwargs):
            self.columns.append(name)

        def add_row(self, *values):
            self.rows.append(values)

        def __str__(self):
            lines = [self.title] if self.title else []
            lines.append(" | ".join(self.columns))
            lines.extend(
                " | ".join(str(v) for v in row)
                for row in self.rows
            )
            return "\n".join(lines)

    class Panel:
        def __init__(self, content, **kwargs):
            self.content = content

        def __str__(self):
            return self.content

    class box:
        DOUBLE = ROUNDED = None


# ==========================================
# CONFIGURACION
# ==========================================

console = Console()

BASE_DIR = Path(__file__).parent
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

history = []
last_scan = []

INTERFACE = "en0"


# ==========================================
# 1. BANNER
# ==========================================

def banner():

    console.clear()

    console.print(
        Panel(
            "[bold green]WIFI ANALYZER PRO[/bold green]\n"
            "[white]Wireless Network Analysis Tool[/white]\n"
            "[dim]macOS | Python 3 | PRO Edition[/dim]",
            border_style="green",
            box=box.DOUBLE
        )
    )


# ==========================================
# 2. ESCANEAR REDES
# ==========================================

def scan_wifi():

    console.print("\n[cyan]Escaneando redes Wi-Fi...[/cyan]")

    try:

        result = subprocess.run(
            ["system_profiler", "SPAirPortDataType"],
            capture_output=True,
            text=True,
            timeout=45,
            check=True
        )

        networks = parse_networks(result.stdout)

        return networks

    except subprocess.TimeoutExpired:

        console.print("[red]Tiempo de escaneo agotado.[/red]")
        return []

    except subprocess.CalledProcessError as error:

        console.print("[red]Error del sistema:[/red]")
        console.print(error.stderr)
        return []

    except FileNotFoundError:

        console.print("[red]system_profiler no encontrado.[/red]")
        return []


# ==========================================
# 3. PROCESAR REDES
# ==========================================

def parse_networks(data):

    networks = []
    current = None
    inside_networks = False

    for line in data.splitlines():

        if "Other Local Wi-Fi Networks:" in line:

            inside_networks = True
            continue

        if not inside_networks:
            continue

        match = re.match(r'^\s{10,}(.+):\s*$', line)

        if match:

            name = match.group(1).strip()

            if current:
                networks.append(current)

            current = {
                "SSID": name,
                "Channel": "N/D",
                "Band": "N/D",
                "Signal": None,
                "Noise": None,
                "Security": "N/D",
                "PHY": "N/D"
            }

            continue

        if current is None:
            continue

        if "PHY Mode:" in line:

            current["PHY"] = line.split(":", 1)[1].strip()

        elif "Channel:" in line:

            channel = line.split(":", 1)[1].strip()

            current["Channel"] = channel

            band = re.search(r'\((\d+GHz)', channel)

            if band:

                current["Band"] = band.group(1)

            else:

                number = re.search(r'\d+', channel)

                if number:

                    ch = int(number.group())

                    if 1 <= ch <= 14:
                        current["Band"] = "2GHz"

                    elif 32 <= ch <= 177:
                        current["Band"] = "5GHz"

                    elif 1 <= ch <= 233:
                        current["Band"] = "6GHz"

        elif "Security:" in line:

            current["Security"] = line.split(":", 1)[1].strip()

        elif "Signal / Noise:" in line:

            values = re.findall(r'-?\d+', line)

            if len(values) >= 2:

                current["Signal"] = int(values[0])
                current["Noise"] = int(values[1])

    if current:
        networks.append(current)

    timestamp = datetime.now().isoformat(timespec="seconds")

    for network in networks:
        network["Timestamp"] = timestamp

    return networks


# ==========================================
# 4. CALIDAD DE SENAL
# ==========================================

def signal_quality(signal):

    if signal is None:
        return "Desconocida"

    if signal >= -50:
        return "Excelente"

    elif signal >= -60:
        return "Muy buena"

    elif signal >= -70:
        return "Buena"

    elif signal >= -80:
        return "Regular"

    return "Debil"


# ==========================================
# 5. MOSTRAR REDES
# ==========================================

def show_networks(networks):

    if not networks:

        console.print("[yellow]No se encontraron redes.[/yellow]")
        return

    table = Table(
        title="REDES WI-FI DETECTADAS",
        box=box.ROUNDED,
        border_style="green"
    )

    table.add_column("#")
    table.add_column("SSID", style="cyan")
    table.add_column("Canal")
    table.add_column("Banda")
    table.add_column("Señal")
    table.add_column("Calidad")
    table.add_column("Seguridad")

    for i, network in enumerate(networks, 1):

        signal = network["Signal"]

        signal_text = (
            f"{signal} dBm"
            if signal is not None
            else "N/D"
        )

        table.add_row(
            str(i),
            network["SSID"],
            network["Channel"],
            network["Band"],
            signal_text,
            signal_quality(signal),
            network["Security"]
        )

    console.print(table)

    console.print(
        f"\n[green]Total: {len(networks)} redes[/green]"
    )


# ==========================================
# 6. ESTADISTICAS
# ==========================================

def show_statistics(networks):

    if not networks:

        console.print("[yellow]Primero escanea redes.[/yellow]")
        return

    security = Counter(
        network["Security"]
        for network in networks
    )

    signals = [
        network["Signal"]
        for network in networks
        if network["Signal"] is not None
    ]

    average = (
        sum(signals) / len(signals)
        if signals
        else None
    )

    console.print("\n[bold green]ESTADISTICAS[/bold green]")

    console.print(f"Redes detectadas: {len(networks)}")

    if average is not None:

        console.print(
            f"Señal promedio: {average:.1f} dBm"
        )

    console.print("\n[cyan]Seguridad:[/cyan]")

    for name, count in security.most_common():

        console.print(f"{name}: {count}")


# ==========================================
# 7. ANALISIS DE CANALES
# ==========================================

def analyze_channels(networks):

    if not networks:

        console.print("[yellow]Primero escanea redes.[/yellow]")
        return

    channels = Counter(
        (
            network["Band"],
            network["Channel"].split(" ")[0]
        )
        for network in networks
        if network["Channel"] != "N/D"
    )

    table = Table(
        title="ANALISIS DE CANALES",
        box=box.ROUNDED
    )

    table.add_column("Banda")
    table.add_column("Canal")
    table.add_column("Redes", justify="right")

    for (band, channel), count in sorted(channels.items()):

        table.add_row(
            band,
            channel,
            str(count)
        )

    console.print(table)


# ==========================================
# 8. EXPORTAR CSV
# ==========================================

def export_csv():

    if not history:

        console.print("[yellow]No hay datos para exportar.[/yellow]")
        return

    filename = (
        "wifi_report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".csv"
    )

    filepath = REPORT_DIR / filename

    fields = [
        "Timestamp",
        "SSID",
        "Channel",
        "Band",
        "Signal",
        "Noise",
        "Security",
        "PHY"
    ]

    try:

        with open(
            filepath,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fields
            )

            writer.writeheader()
            writer.writerows(history)

        console.print(
            f"\n[green]Informe guardado:[/green] {filepath}"
        )

    except OSError as error:

        console.print(f"[red]Error: {error}[/red]")


# ==========================================
# 9. REDES GUARDADAS
# ==========================================

def saved_wifi_networks():

    console.print("\n[cyan]Consultando redes guardadas...[/cyan]")

    try:

        result = subprocess.run(
            [
                "networksetup",
                "-listpreferredwirelessnetworks",
                INTERFACE
            ],
            capture_output=True,
            text=True,
            check=True
        )

        names = [
            line.strip()
            for line in result.stdout.splitlines()[1:]
            if line.strip()
        ]

        if not names:

            console.print("[yellow]No hay redes guardadas.[/yellow]")
            return []

        table = Table(
            title="REDES GUARDADAS",
            box=box.ROUNDED
        )

        table.add_column("#")
        table.add_column("SSID", style="cyan")

        for i, name in enumerate(names, 1):

            table.add_row(str(i), name)

        console.print(table)

        return names

    except subprocess.CalledProcessError as error:

        console.print(f"[red]Error: {error.stderr}[/red]")
        return []


# ==========================================
# 10. ACCESO AL LLAVERO
# ==========================================

def consult_own_wifi_password():

    names = saved_wifi_networks()

    if not names:
        return

    try:

        number = int(
            input("\nSelecciona una red: ")
        )

        if number < 1 or number > len(names):

            console.print("[red]Número inválido.[/red]")
            return

        wifi = names[number - 1]

        console.print(
            f"\n[cyan]Red seleccionada: {wifi}[/cyan]"
        )

        console.print(
            "[yellow]Abriendo Acceso a Llaveros...[/yellow]"
        )

        subprocess.run(
            ["open", "-a", "Keychain Access"],
            check=False
        )

        console.print(
            "\nBusca el nombre de la red en Acceso a Llaveros."
        )

        console.print(
            "Abre su registro y selecciona "
            "'Mostrar contraseña' para consultar "
            "una credencial propia autorizada."
        )

    except ValueError:

        console.print("[red]Introduce un número válido.[/red]")


# ==========================================
# 11. MONITOREO
# ==========================================

def monitor():

    global last_scan

    try:

        interval = int(
            input("\nIntervalo en segundos: ")
        )

        if not 15 <= interval <= 3600:

            console.print("[yellow]Intervalo inválido.[/yellow]")
            return

    except ValueError:

        console.print("[red]Introduce un número.[/red]")
        return

    console.print(
        "\n[green]Monitoreo iniciado. CTRL+C para detener.[/green]"
    )

    try:

        while True:

            networks = scan_wifi()

            if networks:

                last_scan = networks
                history.extend(networks)

                banner()
                show_networks(networks)

            time.sleep(interval)

    except KeyboardInterrupt:

        console.print("\n[yellow]Monitoreo detenido.[/yellow]")


# ==========================================
# 12. MENU
# ==========================================

def main():

    global last_scan

    while True:

        banner()

        console.print("[bold cyan]MENU PRINCIPAL[/bold cyan]\n")

        console.print("[1] Escanear redes cercanas")
        console.print("[2] Analizar intensidad de señal")
        console.print("[3] Analizar canales Wi-Fi")
        console.print("[4] Estadísticas de seguridad")
        console.print("[5] Monitoreo periódico")
        console.print("[6] Exportar CSV")
        console.print("[7] Listar redes guardadas")
        console.print("[8] Abrir credenciales propias")
        console.print("[0] Salir")

        option = input(
            "\nSelecciona una opción: "
        ).strip()

        if option == "1":

            last_scan = scan_wifi()
            history.extend(last_scan)

            show_networks(last_scan)

        elif option == "2":

            if not last_scan:

                last_scan = scan_wifi()
                history.extend(last_scan)

            show_networks(last_scan)

        elif option == "3":

            analyze_channels(last_scan)

        elif option == "4":

            show_statistics(last_scan)

        elif option == "5":

            monitor()

        elif option == "6":

            export_csv()

        elif option == "7":

            saved_wifi_networks()

        elif option == "8":

            consult_own_wifi_password()

        elif option == "0":

            console.print(
                "\n[green]Cerrando WiFi Analyzer PRO...[/green]"
            )

            break

        else:

            console.print("[red]Opción no válida.[/red]")

        input("\nPresiona ENTER para continuar...")


# ==========================================
# INICIO
# ==========================================

if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        console.print("\n[yellow]Programa interrumpido.[/yellow]")
