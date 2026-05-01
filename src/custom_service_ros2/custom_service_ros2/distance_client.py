import sys

import rclpy
from rclpy.node import Node

from custom_srv_interfaces.srv import ComputeDistance


class DistanceClient(Node):
    def __init__(self):
        super().__init__('distance_client')
        self._client = self.create_client(ComputeDistance, 'compute_distance')

    def send_request(self, x1: float, y1: float, x2: float, y2: float):
        req = ComputeDistance.Request()
        req.x1, req.y1 = x1, y1
        req.x2, req.y2 = x2, y2

        self.get_logger().info(f'Envoi requête : ({x1}, {y1}) -> ({x2}, {y2})')
        self._client.wait_for_service(timeout_sec=5.0)

        future = self._client.call_async(req)
        rclpy.spin_until_future_complete(self, future)

        response = future.result()
        self.get_logger().info(f'Réponse : {response.message}')
        return response


def main(args=None):
    rclpy.init(args=args)

    x1 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
    y1 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    x2 = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
    y2 = float(sys.argv[4]) if len(sys.argv) > 4 else 4.0

    client = DistanceClient()
    client.send_request(x1, y1, x2, y2)
    client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
