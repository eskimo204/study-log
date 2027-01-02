import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from turtlesim.srv import Spawn
from turtlesim.action import RotateAbsolute
from rcl_interfaces.srv import SetParameters
from rcl_interfaces.msg import Parameter, ParameterValue, ParameterType


class TurtleMissionNode(Node):
    def __init__(self):
        super().__init__('turtle_mission_node')

        # 1) Service Client: 거북이 소환
        self.spawn_cli = self.create_client(Spawn, '/spawn')

        # 2) Action Client: 절대 각도 회전
        self.rotate_cli = ActionClient(self, RotateAbsolute, '/turtle1/rotate_absolute')

        # 3) Parameter Service Client: /turtlesim 배경색 변경
        self.param_cli = self.create_client(SetParameters, '/turtlesim/set_parameters')

    def call_spawn(self, x, y, theta, name):
        self.spawn_cli.wait_for_service(timeout_sec=3.0)
        req = Spawn.Request()
        req.x = float(x)
        req.y = float(y)
        req.theta = float(theta)
        req.name = name

        future = self.spawn_cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        res = future.result()
        self.get_logger().info(f'[Service] 소환 완료: {res.name}')

    def set_bg_color(self, r, g, b):
        self.param_cli.wait_for_service(timeout_sec=3.0)
        req = SetParameters.Request()
        req.parameters = [
            Parameter(
                name='background_r',
                value=ParameterValue(type=ParameterType.PARAMETER_INTEGER, integer_value=r),
            ),
            Parameter(
                name='background_g',
                value=ParameterValue(type=ParameterType.PARAMETER_INTEGER, integer_value=g),
            ),
            Parameter(
                name='background_b',
                value=ParameterValue(type=ParameterType.PARAMETER_INTEGER, integer_value=b),
            ),
        ]
        future = self.param_cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        self.get_logger().info(f'[Parameter] 배경색 변경 완료: RGB({r}, {g}, {b})')

    def feedback_cb(self, feedback_msg):
        rem = feedback_msg.feedback.remaining
        self.get_logger().info(f'[Action Feedback] 남은 각도: {rem:.3f} rad')

    def send_rotate_goal(self, theta):
        self.rotate_cli.wait_for_server(timeout_sec=3.0)
        goal = RotateAbsolute.Goal()
        goal.theta = float(theta)

        send_future = self.rotate_cli.send_goal_async(goal, feedback_callback=self.feedback_cb)
        rclpy.spin_until_future_complete(self, send_future)
        goal_handle = send_future.result()

        if not goal_handle.accepted:
            self.get_logger().error('[Action] 목표가 거절되었습니다.')
            return

        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)
        delta = result_future.result().result.delta
        self.get_logger().info(f'[Action Result] 회전 완료! 총 변화량: {delta:.3f} rad')


def main():
    rclpy.init()
    node = TurtleMissionNode()

    # 순서대로 자동 미션 수행
    node.set_bg_color(40, 180, 130)          # 에메랄드색 배경
    node.call_spawn(2.5, 2.5, 0.0, 'bot_a')  # bot_a 소환
    node.send_rotate_goal(3.14)              # turtle1 180도 회전 (피드백 출력)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
