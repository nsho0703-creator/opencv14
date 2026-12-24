# print(__name__)
import torch.nn as nn

IMAGE_SIZE = 64
CLASSES = ["paper", "rock", "scissors"]


class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()  # super() == 부모 Class의 생성자 호출
        self.features = nn.Sequential(  # 앞에서의 output -- 다음에서 input ex) 16-32-64
            nn.Conv2d(3, 16, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
        )

        self.classifier = nn.Sequential(
            nn.Flatten(), nn.Linear(64 * 8 * 8, 128), nn.ReLU(), nn.Linear(128, 3)
        )

    def forward(self, x):
        x = self.features(x)
        return self.classifier(x)
