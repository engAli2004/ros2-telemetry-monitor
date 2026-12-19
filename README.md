# ROS 2 Robot Health Telemetry (Gazebo → Foxglove)
**ROS 2 Humble · Gazebo Classic · TurtleBot3 · Foxglove Studio**

A small ROS 2 package that turns a simulated robot's odometry into two health signals, motor temperature and battery level, and streams them to a Foxglove dashboard. The point is observability: seeing estimated hardware state live next to the robot's motion.

## How it works
| Part | Details |
|---|---|
| Simulation | TurtleBot3 Burger in a Gazebo Classic empty world |
| `diagnostic_node` (`robot_health_monitor`) | Subscribes to `/odom`; publishes `/health/motor_temp` (°C) and `/health/battery_level` (%) as `std_msgs/Float32` at 2 Hz |
| Dashboard | `foxglove_bridge` WebSocket (port 8765) + the layout in `dashboard_layout.json` |

### Models (simple, illustrative)
Both are updated on every `/odom` message, using `s = sqrt(v² + ω²)` from the odometry twist:

- **Motor temperature:** `T += 2.5·s² − 0.5`, never below 25 °C. The `s²` heating term is a rough stand-in for copper losses (`P = I²R`): current is not measured, so speed is used as a proxy.
- **Battery level:** `B −= 0.01 + 0.05·s` (constant electronics drain plus a motion-dependent drain).

These are tuning-style models, not identified from motor or battery data.

## Run it
Requirements: Ubuntu 22.04, ROS 2 Humble, TurtleBot3 simulation packages, `foxglove_bridge`, Foxglove Studio.

```bash
# terminal 1: simulation
source /opt/ros/humble/setup.bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo empty_world.launch.py

# terminal 2: build and run the health node (repo cloned as ~/telemetry_ws)
source /opt/ros/humble/setup.bash
cd ~/telemetry_ws
colcon build
source install/setup.bash
ros2 run robot_health_monitor diagnostic_node

# terminal 3: Foxglove bridge
source /opt/ros/humble/setup.bash
ros2 launch foxglove_bridge foxglove_bridge_launch.xml

# terminal 4: drive the robot
export TURTLEBOT3_MODEL=burger
ros2 run turtlebot3_teleop teleop_keyboard
```
In Foxglove Studio, open a connection to `ws://localhost:8765` and import `dashboard_layout.json` as the layout.

## Limitations
- The updates are per message, not per second: the temperature and battery rates depend on how often `/odom` is published.
- Linear (m/s) and angular (rad/s) speeds are combined into one number, so the units are mixed.
- At TurtleBot3 Burger speeds the heating term only beats the 0.5 °C cooling term during fast turns.
- The battery level is not clamped at 0 %.
- Simulation only; not validated against real motor or battery measurements.

## Next steps
- Make both models time-based (use the time between messages) with a first-order thermal model: `dT/dt = k·P − (T − T_ambient)/τ`.
- Use wheel joint efforts or commanded wheel speeds instead of body speed.
- Calibrate the constants against a real TurtleBot3 log.

## License
MIT. See [LICENSE](LICENSE).
