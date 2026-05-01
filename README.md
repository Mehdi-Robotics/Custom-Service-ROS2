# Custom Service ROS2

Création et utilisation d'un service personnalisé `ComputeDistance` qui calcule la distance euclidienne entre deux points 2D.

## Prérequis

- ROS2 Jazzy

## Structure

```
src/
├── custom_srv_interfaces/          # Définition du service ComputeDistance.srv
│   └── srv/ComputeDistance.srv
└── custom_service_ros2/            # Service Server et Client
    └── custom_service_ros2/
        ├── distance_server.py
        └── distance_client.py
```

**ComputeDistance.srv :**
```
float32 x1
float32 y1
float32 x2
float32 y2
---
float32 distance
string message
```

## Build

```bash
source /opt/ros/jazzy/setup.bash
git clone https://github.com/Mehdi-Robotics/Custom-Service-ROS2.git
cd Custom-Service-ROS2

colcon build --packages-select custom_srv_interfaces
source install/setup.bash
colcon build --packages-select custom_service_ros2
source install/setup.bash
```

## Lancement

**Terminal 1 — serveur :**
```bash
source install/setup.bash
ros2 run custom_service_ros2 distance_server
```

**Terminal 2 — client (x1=0, y1=0, x2=3, y2=4) :**
```bash
source install/setup.bash
ros2 run custom_service_ros2 distance_client 0.0 0.0 3.0 4.0
```

Appel direct via CLI :
```bash
ros2 service call /compute_distance custom_srv_interfaces/srv/ComputeDistance \
  "{x1: 0.0, y1: 0.0, x2: 3.0, y2: 4.0}"
```

## Comportement attendu

```
[distance_server] Distance entre (0.00, 0.00) et (3.00, 4.00) = 5.0000 m
[distance_client] Réponse : Distance entre (0.00, 0.00) et (3.00, 4.00) = 5.0000 m
```
