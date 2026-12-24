import torch
from torch.utils.data import Dataset
from torch.utils.data import DataLoader
from torch import nn

def generate_data(
        lines: int = 1,
        num_points_per_line: int = 5,
        noise_points: int = 10,
        sigma: float = 0.0,
        shuffle = True,
        return_y_levels: bool = False
):
    """
    This method generates one instance of the problem. It consists of 'lines' lines and 'num_points_per_line'
    points on each of these lines. Points on the lines may be disturbed with Gaussian y-noise and standard deviation 'sigma'.
    It consists of 'noise_points' points anywhere in the unit square.

    :param return_y_levels: Whether to return y-level models of lines
    :param lines: Number of x-axis parallel lines
    :param num_points_per_line: Number of points per line to draw
    :param noise_points: Number of noise points to draw
    :param sigma: Standard deviation of y-noise added to each point on a line
    :param shuffle: Shuffle points around (just to make sure say that points are generated in the unit square before adding vertical noise. Clipping would change the distribution and can create artificial concentrations at the boundaries. that the first n points are not the ones on lines)
    :return:
    """
    num_points = num_points_per_line * lines + noise_points

    points = torch.zeros(size=(num_points, 2))

    # x coordinates
    x = torch.rand(num_points)

    points[:, 0] = x

    # y coordinates
    shift = torch.rand(lines)

    for i in range(lines):
        points[i*num_points_per_line:(i + 1)*num_points_per_line, 1] = shift[i]

    # apply noise to y-coordinates of points on lines
    points[:num_points_per_line*lines, 1] += torch.randn(num_points_per_line*lines)*sigma

    points[lines*num_points_per_line:, 1] = torch.rand(noise_points)

    labels = torch.zeros(num_points)
    labels[:lines*num_points_per_line] = 1

    if shuffle:
        r = torch.randperm(num_points)
        points = points[r]
        labels = labels[r]

    if return_y_levels:
        return points, labels, shift

    return points, labels


class ParallelLinesDataset(Dataset):

    def __init__(self,
                 lines: int,
                 num_points_per_line: int,
                 noise: int,
                 sigma: float,
                 size: int
                 ):
        """

        :param lines: See :func:`generate_data`
        :param num_points_per_line: See :func:`generate_data`
        :param noise: See :func:`generate_data`
        :param sigma: See :func:`generate_data`
        :param size: Number of unique examples in this dataset. The data is generated upfront and stored in memory.
        """

        super(ParallelLinesDataset, self).__init__()

        num_points = num_points_per_line * lines + noise

        self.size = size
        self.data = torch.zeros(size=(size, num_points, 2))
        self.labels = torch.zeros(size=(size, num_points))

        for i in range(size):
            points, labels = generate_data(num_points_per_line=num_points_per_line, lines=lines, noise_points=noise, sigma=sigma)
            self.data[i, :, :] = points
            self.labels[i, :] = labels

    def __len__(self):
        return self.size

    def __getitem__(self, idx):
        return self.data[idx], self.labels[idx]

class TransformerBlock(nn.Module):
    def __init__(self, d: int, num_heads: int):
        super().__init__()
        # Bottom half of Figure 1
        self.ln1 = nn.LayerNorm(d)
        self.attn = nn.MultiheadAttention(
            embed_dim=d, num_heads=num_heads, batch_first=True
        )

        # Top half of Figure 1: d -> 4d -> GELU -> d
        self.ln2 = nn.LayerNorm(d)
        self.ffn = nn.Sequential(
            # TODO 1: add the two nn.Linear layers with nn.GELU() in between
            # Feed-Forward Network
            nn.Linear(d, 4 * d),
            nn.GELU(),
            nn.Linear(4 * d, d)
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x has shape (B, N, d)

        # TODO 2: Pre-LayerNorm + Self-Attention + Residual connection
        h = self.ln1(x)
        attn_out, _ = self.attn(h, h, h, need_weights=False)
        x = x + attn_out
        # TODO 3: Pre-LayerNorm + FFN + Residual connection
        h = self.ln2(x)
        ffn_out = self.ffn(h)
        x = x + ffn_out

        return x

class LinePointClassifier(nn.Module):
    def __init__(self, d: int = 64, num_heads: int = 4, num_layers: int = 3):
        super().__init__()
        # TODO 1: Input embedding MLP: 2 -> d -> GELU -> d
        self.input_embed = nn.Sequential(
            nn.Linear(2, d),
            nn.GELU(),
            nn.Linear(d, d)
        )

        # TODO 2: Stack of `num_layers` TransformerBlock(d, num_heads) in an nn.ModuleList
        self.blocks = nn.ModuleList([
            TransformerBlock(d, num_heads) for _ in range(num_layers)
        ])

        # TODO 3: Final LayerNorm(d) and linear classification head (d -> 1)
        self.final_ln = nn.LayerNorm(d)
        self.head = nn.Linear(d, 1)

    def forward(self, points: torch.Tensor) -> torch.Tensor:
        # points: (B, N, 2)
        # TODO 4:
        #   1. Embed points -> (B, N, d)
        #   2. Loop over self.blocks -> (B, N, d)
        #   3. Apply final_ln and head -> (B, N, 1)
        #   4. Squeeze the last dimension -> logits of shape (B, N)
        x = self.input_embed(points)
        for block in self.blocks:
            x = block(x)
        x = self.final_ln(x)
        logits = self.head(x).squeeze(-1)

        return logits


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Baseline datasets (Figure 2 setup: nl=2, pl=10, pn=20, sigma=0.01)
train_ds = ParallelLinesDataset(lines=2, num_points_per_line=10, noise=20, sigma=0.01, size=5000)
val_ds   = ParallelLinesDataset(lines=2, num_points_per_line=10, noise=20, sigma=0.01, size=1000)

train_loader = DataLoader(train_ds, batch_size=64, shuffle=True)
val_loader   = DataLoader(val_ds,   batch_size=64, shuffle=False)

model = LinePointClassifier(d=64, num_heads=4, num_layers=3).to(device)
criterion = nn.BCEWithLogitsLoss()
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)


def evaluate(model, loader, criterion, device):
    model.eval()
    total_loss, total_points = 0.0, 0
    tp = fp = fn = tn = 0

    # TODO 1: disable gradient tracking with torch.no_grad()
    #   Loop over (points, labels) in loader:
    #     - move points, labels to device
    #     - compute logits and loss
    #     - accumulate total_loss += loss.item() * points.size(0) * points.size(1)
    #     - compute binary preds = (logits > 0).float()
    #     - update tp, fp, fn, tn and total_points
    for points, labels in loader:
        points, labels = points.to(device), labels.to(device)
        with torch.no_grad():
            logits = model(points)
            loss = criterion(logits, labels)
            total_loss += loss.item() * points.size(0) * points.size(1)
            preds = (logits > 0).float()
            tp += ((preds == 1) & (labels == 1)).sum().item()
            fp += ((preds == 1) & (labels == 0)).sum().item()
            fn += ((preds == 0) & (labels == 1)).sum().item()
            tn += ((preds == 0) & (labels == 0)).sum().item()
            total_points += points.size(0) * points.size(1)

    acc = (tp + tn) / total_points
    precision = tp / (tp + fp + 1e-8)
    recall = tp / (tp + fn + 1e-8)
    f1 = 2 * precision * recall / (precision + recall + 1e-8)
    return total_loss / total_points, acc, f1


epochs = 30
for epoch in range(1, epochs + 1):
    model.train()
    for points, labels in train_loader:
        points, labels = points.to(device), labels.to(device)

        # TODO 2: standard 5-line PyTorch optimization step
        #   1) zero gradients
        #   2) forward pass -> logits
        #   3) compute loss
        #   4) backward pass
        #   5) optimizer step
        optimizer.zero_grad()
        logits = model(points)
        loss = criterion(logits, labels)
        loss.backward()
        optimizer.step()

    if epoch % 5 == 0 or epoch == 1:
        val_loss, val_acc, val_f1 = evaluate(model, val_loader, criterion, device)
        print(f"Epoch {epoch:2d} | Val Loss: {val_loss:.4f} | Val Acc: {val_acc:.4f} | Val F1: {val_f1:.4f}")