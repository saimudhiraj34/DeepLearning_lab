import cv2

# Example detection regions with label (x1, y1, x2, y2, label)
detections = [
    (50, 50, 150, 150, "Degradable"),
    (200, 100, 300, 200, "Non-Degradable")
]

# Mouse callback function
def on_mouse(event, x, y, flags, param):
    display_image = param.copy()

    if event == cv2.EVENT_MOUSEMOVE:
        show_label = None

        for (x1, y1, x2, y2, label) in detections:
            if x1 <= x <= x2 and y1 <= y <= y2:
                show_label = label
                break

        if show_label:
            cv2.putText(display_image, show_label, (x + 10, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2,
                        lineType=cv2.LINE_AA)

    cv2.imshow("Garbage Image", display_image)

# Load image
image = cv2.imread(r"ss.jpg")
if image is None:
    print("Error: Failed to load image. Check the path.")
    exit()

# Create window and set callback
cv2.namedWindow("Garbage Image")
cv2.setMouseCallback("Garbage Image", on_mouse, image)

# Display loop
while True:
    cv2.imshow("Garbage Image", image)
    if cv2.waitKey(20) & 0xFF == 27:  # Press ESC to quit
        break

cv2.destroyAllWindows()
