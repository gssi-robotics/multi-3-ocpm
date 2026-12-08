# Multi-3 Light

Lightweight ROS2-based implementation of Multi-3 for robotic mission execution process mining


## Deploy and run tests (Docker)

From the repository root, build the Docker image and create the host directory for test logs.

```bash
docker build -t multi3-test .
mkdir -p execution_logs
```

Run a single configuration with its filename relative to `tests/configurations`.

```bash
docker run --rm -it \
  -v "$PWD/execution_logs:/root/ros2_ws/logs" \
  --entrypoint /bin/bash multi3-test \
  -lc 'source /opt/ros/humble/setup.bash &&
       source /root/ros2_ws/install/setup.bash &&
       python3 tests/run_tests.py order_management_baseline.txt'
```

Run every `.txt` configuration in a folder within `tests/configurations` sequentially with `--batch`.

```bash
docker run --rm -it \
  -v "$PWD/execution_logs/scalability:/root/ros2_ws/logs" \
  --entrypoint /bin/bash multi3-test \
  -lc 'source /opt/ros/humble/setup.bash &&
       source /root/ros2_ws/install/setup.bash &&
       python3 tests/run_tests.py --batch scalability'
```

Both commands write logs to `execution_logs/` on the host. A batch continues after failed tests and exits with a nonzero status if any test fails.
