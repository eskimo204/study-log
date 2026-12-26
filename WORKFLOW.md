# 개발 환경 & GitHub 복습 치트시트

매주 토요일 전공 예습(ROS 2) 및 학습 기록 업로드 시 참고하는 기본 루틴입니다.

## 1. WSL2 (Ubuntu 24.04) 실행 및 기본 조작
- PowerShell에서 Ubuntu 진입: `wsl -d Ubuntu-24.04`
- 홈 폴더로 이동: `cd ~`
- 작업 중인 명령 중단: `Ctrl + C`
- 입력 중인 줄 지우기: Ubuntu `Ctrl + U` / PowerShell `Esc`
- 터미널 화면 비우기: `Ctrl + L`
- Windows 탐색기에서 WSL 폴더 열기: 주소창에 `\\wsl$\Ubuntu-24.04\home\cwhong\study-log`

## 2. ROS 2 Jazzy 기본 실행 흐름
- 설치된 ROS 2 환경은 `~/.bashrc`에 등록되어 터미널 열면 자동 로드됨
- 실행 예시 (터미널 3개 활용):
  1. `ros2 run turtlesim turtlesim_node` (시뮬레이터)
  2. `ros2 run turtlesim turtle_teleop_key` (키보드 조종)
  3. `ros2 topic echo /turtle1/cmd_vel` (실시간 토픽 데이터 확인)
- 상태 점검 필수 명령어:
  - `ros2 node list` : 실행 중인 노드 목록
  - `ros2 topic list` : 활성 토픽 목록
  - `ros2 topic info <토픽명>` : 메시지 타입 및 Pub/Sub 개수
  - `rqt_graph` : 노드-토픽 연결 구조 시각화 (`Nodes/Topics (active)` 선택 후 새로고침)

## 3. 매주 GitHub에 정리 글 올리는 4줄 루틴
    cd ~/study-log
    git pull
    git add .
    git commit -m "docs: 오늘 정리한 내용 한 줄 요약"
    git push

## 4. 마크다운에 이미지 넣는 법
1. `ros2/images/` 폴더에 이미지 파일 저장 (예: `rqt_graph.png`)
2. 마크다운 본문에 `[./images/rqt_graph.png]` 추가 후 위 3번 루틴으로 push
