# ROS2 Robot Interface

Projekt interfejsu graficznego do sterowania robotem mobilnym TurtleBot3 z wykorzystaniem ROS 2. Interfejs umożliwia wysyłanie poleceń ruchu poprzez kliknięcie myszką w odpowiednią część okna.

## Funkcjonalności

- Sterowanie ruchem robota za pomocą myszki.
- Kliknięcie w górną połowę okna powoduje jazdę do przodu.
- Kliknięcie w dolną połowę okna powoduje jazdę do tyłu.
- Kliknięcie prawym przyciskiem myszy zatrzymuje ruch.
- Automatyczne zatrzymanie po jednej sekundzie od kliknięcia.
- Publikowanie wiadomości ROS 2 na topicu `/cmd_vel`.

## Wymagania

- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Python 3
- OpenCV i NumPy
- Narzędzie `colcon`
- Środowisko graficzne umożliwiające wyświetlanie okna OpenCV

## Instalacja i budowanie

Poniższe polecenia zakładają, że ROS 2 Jazzy jest już zainstalowany, a kod projektu znajduje się w katalogu `~/ros2-project`.

1. Zainstaluj wymagane pakiety:

   ```bash
   sudo apt update
   sudo apt install python3-opencv python3-numpy python3-colcon-common-extensions \
       ros-jazzy-rclpy ros-jazzy-geometry-msgs ros-jazzy-sensor-msgs ros-jazzy-cv-bridge
   ```

2. Załaduj środowisko ROS 2 i zbuduj projekt:

   ```bash
   cd ~/ros2-project
   source /opt/ros/jazzy/setup.bash
   colcon build --symlink-install
   source install/setup.bash
   ```

## Uruchomienie

W terminalu wykonaj:

```bash
cd ~/ros2-project
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 run robot_interface click_control
```

Powinno pojawić się okno **Robot Interface** z zieloną górną częścią (FORWARD) oraz czerwoną dolną częścią (BACKWARD).

| Lewy przycisk myszy – górna połowa okna | Do przodu: 0,2 m/s |
| Lewy przycisk myszy – dolna połowa okna | Do tyłu: −0,2 m/s |
| Prawy przycisk myszy | Zatrzymanie |

Node publikuje polecenia z częstotliwością 10 Hz. Po upływie jednej sekundy od ostatniego kliknięcia prędkość liniowa wraca do zera.

## Komunikacja ROS 2

| Paczka | `robot_interface` |
| Node | `click_control` |
| Topic publikacji | `/cmd_vel` |
| Typ wiadomości | `geometry_msgs/msg/Twist` |

Pole `linear.x` wiadomości określa prędkość liniową robota. Pozostałe składowe prędkości pozostają równe zero.

## Testowanie bez robota

Pozostaw uruchomiony interfejs i otwórz drugi terminal:

```bash
source /opt/ros/jazzy/setup.bash
ros2 topic echo /cmd_vel
```

Kliknij w obie części okna i sprawdź wartość pola `linear.x`:

- `0.2` – ruch do przodu,
- `-0.2` – ruch do tyłu,
- `0.0` – zatrzymanie.

Test pozwala sprawdzić publikowanie komend bez podłączania fizycznego robota lub uruchamiania symulatora.

## Struktura projektu

```text
ros2-project/
├── README.md
├── .gitignore
└── src/
    └── robot_interface/
        ├── robot_interface/
        │   ├── __init__.py
        │   └── click_control.py
        ├── resource/
        ├── test/
        ├── package.xml
        ├── setup.cfg
        └── setup.py
```

- `click_control.py` – implementacja node'a oraz interfejsu graficznego.
- `setup.py` – konfiguracja paczki Python i rejestracja programu `click_control`.
- `setup.cfg` – konfiguracja instalacji skryptów.
- `package.xml` – metadane paczki ROS 2 i jej zależności.

## Dalszy rozwój

- [ ] Dockerfile i skrypt do uruchamiania aplikacji w kontenerze.
