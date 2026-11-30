Robô Móvel Autônomo com ROS 2

Projeto de desenvolvimento de um robô móvel autônomo para ambientes indoor, utilizando ROS 2 e algoritmos de desvio de obstáculos.

O projeto está dividido em duas partes principais: simulação em ambiente virtual e implementação em um robô físico.

Estrutura do projeto

```text
Robo-Movel-Autonomo-ROS2/
│
├── simulacao/
│   ├── my_robot_bringup/
│   ├── my_robot_controller/
│   ├── my_robot_description/
│   ├── rplidar_ros/
│   └── sllidar_ros2/
│
├── ambiente_real/
│   ├── Motor_bridge
│   ├── Obstacle Avoidance
│   └── arduino
│
└── README.md
```
Simulação

A pasta `simulacao/` contém os pacotes utilizados no desenvolvimento e nos testes do robô em ambiente virtual.

Tecnologias e ferramentas:
- ROS 2 Jazzy Jalisco
- Gazebo Sim
- RViz2
- Python e C++

Ambiente Real

A pasta `ambiente_real/` contém os códigos utilizados na implementação do robô físico.

Principais componentes:
- Raspberry Pi 4
- Arduino Nano 3
- Driver de motores L298N
- Bateria 8v
- PowerBank 3A
- 2 motores Dc
- Chassi em filamento PETG
- Roda boba
- Sensor RPLIDAR A1

Códigos:
- **Motor_bridge:** comunicação entre o ROS 2 e o Arduino.
- **Obstacle Avoidance:** lógica de desvio de obstáculos.
- **Arduino:** controle dos motores do robô.

Ambiente de desenvolvimento

- Sistema operacional: Ubuntu 24.04
- Middleware: ROS 2 Jazzy Jalisco
- Ambiente de Simulações: GAZEBO
- Modelagem: RIVIZ2

Objetivo

Desenvolver e testar um robô móvel capaz de se locomover autonomamente em ambientes internos, utilizando sensores, processamento de dados e algoritmos de desvio de obstáculos.

Autor

Desenvolvido como projeto acadêmico na área de Ciência da Computação.

