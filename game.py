import argparse
import queue
import random
import threading
import time

import pygame as pg
import serial
from serial.tools import list_ports


def reader(port, messages, stop):
    # Read the ESP32 in the background so the game never waits for USB data.
    while not stop.is_set():
        try:
            with serial.Serial(port, 115200, timeout=0.15) as link:
                buf = bytearray()
                while not stop.is_set():
                    buf.extend(link.read(link.in_waiting or 1))
                    while b"\n" in buf:
                        line, _, buf = buf.partition(b"\n")
                        if line.startswith(b"DIST:"):
                            try:
                                cm = float(line[5:])
                            except ValueError:
                                continue
                            if 4 <= cm <= 100:
                                messages.put((time.monotonic(), cm))
                    if len(buf) > 256:
                        buf.clear()
        except (serial.SerialException, OSError):
            stop.wait(0.75)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", help="Windows serial port, e.g. COM5")
    args = parser.parse_args()

    ports = list(list_ports.comports())
    usb = [p for p in ports if p.vid is not None]
    candidates = usb or ports
    if not args.port and len(candidates) != 1:
        print("Choose your ESP32 with --port COMx. Available ports:")
        for p in ports:
            print(p.device, p.description)
        return

    port = args.port or candidates[0].device
    messages, stop = queue.SimpleQueue(), threading.Event()
    pg.init()
    screen = pg.display.set_mode((760, 540))
    pg.display.set_caption("Touchless Flappy Bird")
    font = pg.font.Font(None, 29)
    clock = pg.time.Clock()
    thread = threading.Thread(target=reader, args=(port, messages, stop), daemon=True)
    thread.start()

    near, far = None, None
    state = "near"
    stamp, cm = -100, 0
    y, vy, score = 285.0, 0.0, 0
    pipes = []

    def text(s, x, y):
        screen.blit(font.render(s, True, (18, 35, 55)), (x, y))

    try:
        while True:
            dt = min(clock.tick(60) / 1000, 0.035)
            while True:
                try:
                    stamp, cm = messages.get_nowait()
                except queue.Empty:
                    break
            fresh = time.monotonic() - stamp < 0.35

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return
                if event.type != pg.KEYDOWN:
                    continue
                if event.key == pg.K_ESCAPE:
                    return
                if event.key == pg.K_c:
                    state = "near"
                    pipes.clear()
                if event.key != pg.K_RETURN or not fresh:
                    continue
                if state == "near":
                    near, state = cm, "far"
                elif state == "far" and cm >= near + 8:
                    far, state = cm, "ready"
                elif state in ("ready", "over"):
                    y, vy, score = 285.0, 0.0, 0
                    pipes = [[760.0, 285, False]]
                    state = "play"

            if state == "play" and fresh:
                # Turn hand distance into a target height, then steer smoothly.
                ratio = max(0.0, min(1.0, (cm - near) / (far - near)))
                target = 95 + 380 * ratio
                gravity = 850.0
                lift = max(0.0, min(2400.0, gravity + 45 * (y - target) + 12 * vy))
                vy = max(-450.0, min(450.0, vy + (gravity - lift) * dt))
                y += vy * dt

                speed = min(235, 155 + 4 * score)
                for pipe in pipes:
                    pipe[0] -= speed * dt
                if pipes[-1][0] < 490:
                    center = max(168, min(406, pipes[-1][1] + random.randint(-100, 100)))
                    pipes.append([760.0, center, False])
                pipes = [p for p in pipes if p[0] > -74]

                if y - 14 < 50 or y + 14 > 522:
                    state = "over"
                for pipe in pipes:
                    x, center, passed = pipe
                    if x < 174 and x + 74 > 146 and abs(y - center) + 14 > 81:
                        state = "over"
                    if not passed and x + 74 < 146 and state == "play":
                        score += 1
                        pipe[2] = True

            screen.fill((174, 225, 250))
            pg.draw.rect(screen, (114, 172, 73), (0, 522, 760, 18))
            for x, center, _ in pipes:
                for top, bottom in ((50, center - 81), (center + 81, 522)):
                    pg.draw.rect(
                        screen, (50, 154, 73),
                        (int(x), top, 74, bottom - top), border_radius=5
                    )
            pg.draw.circle(screen, (255, 212, 44), (160, round(y)), 14)
            pg.draw.circle(screen, (255, 255, 255), (166, round(y) - 4), 6)
            pg.draw.circle(screen, (20, 30, 40), (168, round(y) - 4), 2)
            text(f"Score: {score}", 14, 15)
            text(f"{port}  |  {cm:.1f} cm" if fresh else f"{port}  |  No fresh readings", 260, 15)

            if state != "play" or not fresh:
                status = {
                    "near": "Hold your hand close and steady. Press Enter.",
                    "far": "Move at least 8 cm farther away. Press Enter.",
                    "ready": "Calibrated! Press Enter to start.",
                    "over": f"Game over - score {score}. Press Enter to retry.",
                    "play": "Paused. Put your hand back above the sensor.",
                }[state]
                pg.draw.rect(screen, (240, 248, 252), (70, 205, 620, 108), border_radius=12)
                text(status, 92, 226)
                text("C: recalibrate     Esc: quit", 92, 270)
            pg.display.flip()
    finally:
        stop.set()
        thread.join(1)
        pg.quit()


if __name__ == "__main__":
    main()
