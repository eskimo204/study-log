# ROS 2 서비스 · 액션 · 파라미터 및 Python(`rclpy`) 실습

- **날짜**: 2027-01-02 (토)
- **환경**: Windows 11 (WSL2) / Ubuntu 24.04 LTS / ROS 2 Jazzy Jalisco

## 1. 핵심 개념 비교

| 구분 | 일상 비유 | 통신 방식 | 언제 쓰나? |
| :--- | :--- | :--- | :--- |
| **Topic** | 라디오 방송 | 단방향 · 연속 스트림 | 센서 값, 속도(`/cmd_vel`) |
| **Service** | 카페 주문 & 수령 | 요청(Request) → 응답(Response) | 화면 초기화, 거북이 소환처럼 짧게 끝나는 일 |
| **Action** | 배달 앱 주문 | 목표 → 피드백(Feedback) → 결과 | 목적지 이동, 각도 회전처럼 오래 걸리고 취소 가능한 일 |
| **Parameter** | 앱 설정 화면 | 노드별 설정값 읽기/변경 | 배경색, 최대 속도 등 동작 옵션 |

## 2. ROS 2 CLI 실습 명령어

```bash
# 1) Service: 거북이 소환 및 초기화
ros2 service list -t
ros2 service call /spawn turtlesim/srv/Spawn "{x: 2.0, y: 2.0, theta: 0.2, name: 'turtle2'}"
ros2 service call /clear std_srvs/srv/Empty

# 2) Action: 절대 각도 회전 (실시간 피드백 출력)
ros2 action list -t
ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 1.57}" --feedback

# 3) Parameter: 배경색 변경
ros2 param list
ros2 param get /turtlesim background_r
ros2 param set /turtlesim background_r 150
```

## 3. Python(`rclpy`) 통합 자동 미션 노드

- 코드 파일: [`ros2/turtle_mission.py`](./turtle_mission.py)
- 하나의 `TurtleMissionNode(Node)` 안에서 아래 3가지를 순차 실행:
  1. `/turtlesim/set_parameters` 서비스로 배경색을 에메랄드색(`RGB 40, 180, 130`)으로 변경
  2. `/spawn` 서비스로 `(2.5, 2.5)` 위치에 `bot_a` 소환
  3. `/turtle1/rotate_absolute` 액션으로 `3.14 rad` 회전 + 실시간 `remaining` 피드백 출력

[./images/02_turtle_mission.png]
