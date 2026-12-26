# ROS 2 설치 및 노드(Node)·토픽(Topic) 기초 실습

- **날짜**: 2026-12-26 (토)
- **환경**: Windows 11 (WSL2) + Ubuntu 24.04 LTS + ROS 2 Jazzy Jalisco

## 1. 환경 구축 및 트러블슈팅
- `wsl --install -d Ubuntu-24.04` 실행 시 `ERROR_ALREADY_EXISTS` 발생
  - `wsl --list --all`로 확인 결과 배포판이 이미 등록되어 있었음 (`docker-desktop`이 기본값)
  - `wsl -d Ubuntu-24.04`로 직접 진입해 리눅스 계정(`cwhong`) 생성 후 정상 구동
- 공식 `ros2-apt-source` 패키지를 통해 `ros-jazzy-desktop` 및 `ros-dev-tools` 설치
- `~/.bashrc`에 `source /opt/ros/jazzy/setup.bash` 추가해 터미널 실행 시 자동 환경 로드

## 2. 핵심 개념 정리
- **노드(Node)**: 로봇 시스템에서 하나의 독립적인 기능을 수행하는 실행 단위
- **토픽(Topic)**: 노드 간 데이터를 비동기적으로 주고받는 단방향 통신 통로 (Publish / Subscribe)
- 구현 언어(C++ / Python)가 달라도 토픽 이름과 메시지 타입만 일치하면 통신 가능

## 3. 실습 내용 및 주요 CLI 명령어
1. `demo_nodes_cpp` talker(C++) ↔ `demo_nodes_py` listener(Python) `/chatter` 통신 확인
2. `turtlesim_node` + `turtle_teleop_key` 실행 후 `/turtle1/cmd_vel` 속도 메시지 실시간 확인
3. `rqt_graph` 실행 (`Nodes/Topics (active)`) → `/teleop_turtle` → `/turtle1/cmd_vel` → `/turtlesim` 연결 구조 확인

    ros2 node list
    ros2 topic list
    ros2 topic info /chatter
    ros2 topic echo /turtle1/cmd_vel
    rqt_graph

## 4. 다음 주 계획 (1/2)
- ROS 2 서비스(Service) · 액션(Action) · 파라미터(Parameter) 실습

## 5. 실습 스크린샷
[./images/turtlesim.png]
[./images/rqt_graph.png]
