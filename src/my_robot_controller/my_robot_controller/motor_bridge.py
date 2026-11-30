#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import serial
import time


class MotorBridge(Node):
    def __init__(self):
        super().__init__('motor_bridge')

        self.declare_parameter('port',     '/dev/ttyUSB0')
        self.declare_parameter('baudrate', 9600)

        port     = self.get_parameter('port').value
        baudrate = self.get_parameter('baudrate').value

        try:
            self.ser = serial.Serial(port, baudrate, timeout=1)
            time.sleep(2.0)
            self.get_logger().info(f'Serial aberta em {port} @ {baudrate}')
        except Exception as e:
            self.get_logger().error(f'Erro ao abrir serial: {e}')
            raise

        self.subscription = self.create_subscription(
            Twist, '/cmd_vel', self.cmd_vel_callback, 10)

        self.get_logger().info('motor_bridge iniciado — ouvindo /cmd_vel')

    def cmd_vel_callback(self, msg: Twist):
        linear  = msg.linear.x
        angular = msg.angular.z

        if linear > 0 and angular == 0.0:
            esq, dir = 1, 1
        elif linear < 0 and angular == 0.0:
            esq, dir = -1, -1
        elif angular > 0 and linear == 0.0:
            esq, dir = 0, 1
        elif angular < 0 and linear == 0.0:
            esq, dir = 1, 0
        else:
            esq, dir = 0, 0

        comando = f'{esq},{dir}\n'
        self.get_logger().info(f'ENVIANDO: {comando.strip()}')

        try:
            self.ser.write(comando.encode('utf-8'))
        except serial.SerialException as e:
            self.get_logger().error(f'Erro serial: {e}')
        except Exception as e:
            self.get_logger().error(f'Erro inesperado: {e}')

    def destroy_node(self):
        try:
            if hasattr(self, 'ser') and self.ser.is_open:
                self.ser.write(b'0,0\n')
                time.sleep(0.1)
                self.ser.close()
        except Exception:
            pass
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = MotorBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

