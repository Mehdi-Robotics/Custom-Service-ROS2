import math

import rclpy
from rclpy.node import Node

from custom_srv_interfaces.srv import ComputeDistance


class DistanceServer(Node):
    def __init__(self):
        super().__init__('distance_server')
        self._srv = self.create_service(
            ComputeDistance,
            'compute_distance',
            self._handle_request,
        )
        self.get_logger().info('Service "compute_distance" prêt — en attente de requêtes.')

    def _handle_request(self, request, response):
        dx = request.x2 - request.x1
        dy = request.y2 - request.y1
        response.distance = math.sqrt(dx ** 2 + dy ** 2)
        response.message = (
            f'Distance entre ({request.x1:.2f}, {request.y1:.2f}) '
            f'et ({request.x2:.2f}, {request.y2:.2f}) = {response.distance:.4f} m'
        )
        self.get_logger().info(response.message)
        return response


def main(args=None):
    rclpy.init(args=args)
    node = DistanceServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
