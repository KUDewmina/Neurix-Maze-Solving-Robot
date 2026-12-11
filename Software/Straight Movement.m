
data = readtable("micromouse_data.csv");

t = data.time_ms / 1000;

left = data.left_encoder;
right = data.right_encoder;

% Convert cumulative encoder counts into velocity
left_velocity = gradient(left) ./ gradient(t);
right_velocity = gradient(right) ./ gradient(t);

left_filtered = smoothdata(left_velocity, 'movmean', 10);
right_filtered = smoothdata(right_velocity, 'movmean', 10);

center_velocity = (left_filtered + right_filtered) / 2;

speed_diff = left_filtered - right_filtered;

figure;

plot(t, left_filtered, 'LineWidth', 1.5);
hold on;
plot(t, right_filtered, 'LineWidth', 1.5);

legend("Left wheel", "Right wheel");
xlabel("Time (s)");
ylabel("Velocity (ticks/s)");
title("Filtered Motor Response");
grid on;

figure;
plot(t, center_velocity, 'LineWidth', 1.5);
xlabel("Time (s)");
ylabel("Center Velocity (ticks/s)");
title("Robot Center Velocity");
grid on;

figure;
plot(t, speed_diff, 'LineWidth', 1.5);
yline(0, '--k', 'LineWidth', 1);
xlabel("Time (s)");
ylabel("Speed Difference (ticks/s)");
title("Wheel Speed Difference (Left - Right)");
grid on;
