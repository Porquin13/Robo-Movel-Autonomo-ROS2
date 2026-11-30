#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
import math

SAFE_DISTANCE  = 0.6
DIST_MINIMA    = 0.15
PULSO_GIRO_S   = 0.1
MIN_TENTATIVAS = 5
MAX_TENTATIVAS = 30

ANDANDO = 'ANDANDO'
PARANDO = 'PARANDO'
GIRANDO = 'GIRANDO'

class ObstacleAvoidance(Node):
    def __init__(self):
        super().__init__('obstacle_avoidance')

        self.subscription = self.create_subscription(
            LaserScan, '/scan', self.scan_callback, 10)
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)

        self.min_frente   = float('inf')
        self.min_esquerda = float('inf')
        self.min_direita  = float('inf')

        self.estado          = ANDANDO
        self.direcao_giro    = 0
        self.tentativas_giro = 0
        self.timer = self.create_timer(PULSO_GIRO_S, self.controle_callback)

        self.get_logger().info('obstacle_avoidance iniciado')

    def publicar(self, linear, angular):
        twist = Twist()
        twist.linear.x  = float(linear)
        twist.angular.z = float(angular)
        self.publisher.publish(twist)

    def scan_callback(self, msg: LaserScan):
        frente   = []
        esquerda = []
        direita  = []

        for i, dist in enumerate(msg.ranges):
            angle = msg.angle_min + i * msg.angle_increment

            if math.isinf(dist) or math.isnan(dist) or dist <= DIST_MINIMA:
                continue

            ang_deg = math.degrees(angle)

            if -30 < ang_deg < 30:
                frente.append(dist)
            elif 30 <= ang_deg <= 150:
                esquerda.append(dist)
            elif -150 <= ang_deg <= -30:
                direita.append(dist)

        self.min_frente   = min(frente)   if frente   else float('inf')
        self.min_esquerda = min(esquerda) if esquerda else float('inf')
        self.min_direita  = min(direita)  if direita  else float('inf')

    def controle_callback(self):
        if self.estado == ANDANDO:
            if self.min_frente < SAFE_DISTANCE:
                self.get_logger().info(f'Obstaculo a {self.min_frente:.2f}m - parando')
                self.publicar(0, 0)
                self.estado = PARANDO
            else:
                self.publicar(1, 0)

        elif self.estado == PARANDO:
            if self.min_esquerda > self.min_direita:
                self.direcao_giro = 1
                self.get_logger().info(f'Vai virar ESQUERDA (esq={self.min_esquerda:.2f}m dir={self.min_direita:.2f}m)')
            else:
                self.direcao_giro = -1
                self.get_logger().info(f'Vai virar DIREITA (esq={self.min_esquerda:.2f}m dir={self.min_direita:.2f}m)')

            self.tentativas_giro = 0
            self.estado = GIRANDO

        elif self.estado == GIRANDO:
            ainda_bloqueado = self.min_frente < SAFE_DISTANCE
            abaixo_minimo   = self.tentativas_giro < MIN_TENTATIVAS
            abaixo_maximo   = self.tentativas_giro < MAX_TENTATIVAS

            if abaixo_maximo and (ainda_bloqueado or abaixo_minimo):
                self.publicar(0, self.direcao_giro)
                self.tentativas_giro += 1
            else:
                self.publicar(0, 0)
                if self.tentativas_giro >= MAX_TENTATIVAS:
                    self.get_logger().warn('Limite de giro atingido - verifique o ambiente')
                else:
                    self.get_logger().info(f'Frente livre apos {self.tentativas_giro} tiquinhos - voltando a andar')
                self.estado = ANDANDO

def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidance()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

