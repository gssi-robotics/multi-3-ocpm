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

Run every `.txt` configuration in a folder within `tests/configurations` sequentially with `--batch`. For scalability runs, `--skill-time-scale 0.1` reduces simulated skill durations to 10% of their usual values.

```bash
docker run --rm -it \
  -v "$PWD/execution_logs/scalability:/root/ros2_ws/logs" \
  --entrypoint /bin/bash multi3-test \
  -lc 'source /opt/ros/humble/setup.bash &&
       source /root/ros2_ws/install/setup.bash &&
       python3 tests/run_tests.py --batch scalability --skill-time-scale 0.1'
```

Both commands write logs to `execution_logs/` on the host. A batch continues after failed tests and exits with a nonzero status if any test fails.

The skill time factor defaults to `1.0` and is recorded in the combined test log. Mission arrival times, ROS timers, and the test timeout still use wall-clock seconds.
