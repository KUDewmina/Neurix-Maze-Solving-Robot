
# Software – Neurix Maze Solving Robot

This section focuses on the robot's motion-control implementation and experimental velocity analysis.

## PID-Based Gyroscope Feedback for Straight Movement

Maintaining a straight trajectory at high speeds requires accurate heading control. Wheel-speed differences and mechanical variations can cause the robot to deviate from its intended direction.

To overcome this, gyroscope feedback is used together with a PID controller to maintain the robot's heading during straight-line movement.

### Control Method

1. **Gyroscope Measurement:** The gyroscope continuously measures the robot's angular velocity.
2. **Heading Estimation:** Angular velocity is integrated over time to estimate the robot's yaw angle.
3. **Error Calculation:** The difference between the target heading and the measured heading is calculated.
4. **PID Correction:** The heading error is processed by a PID controller to determine the required correction.
5. **Motor Adjustment:** The correction is applied differentially to the left and right motor speeds to compensate for heading deviations.

The PID controller is expressed as:

\[
u(t)=K_p e(t)+K_i\int e(t)\,dt+K_d\frac{de(t)}{dt}
\]

Where:
- \(e(t)\) is the heading error.
- \(K_p\) is the proportional gain.
- \(K_i\) is the integral gain.
- \(K_d\) is the derivative gain.
- \(u(t)\) is the motor correction output.

This feedback mechanism helps the robot maintain a consistent heading and achieve more accurate straight-line movement.

## Experimental Velocity Analysis

Velocity measurements were collected directly from the physical robot during testing.

The recorded data was processed using **MATLAB** to generate velocity graphs and analyse the robot's actual motion characteristics.

### Velocity Graphs

<table>
  <tr>
    <td align="center">
      <strong>Individual Wheels</strong><br>
      <img src="../Media/Motor Responses.png" alt="Velocity Graph 1" width="500">
    </td>
    <td align="center">
      <strong>Center Velocity</strong><br>
      <img src="../Media/Center Velocity.png" alt="Velocity Graph 2" width="500">
    </td>
  </tr>
</table>

## Tools Used

- STM32CubeIDE 
- MATLAB (Calculating & Graphing)
- Visual Studio (Encoder Interfacing)
- Arduino IDE (ESP32 C3 Super Mini - Data TX)
