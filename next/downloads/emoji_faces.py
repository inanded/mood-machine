"""Emoji Faces: a made-up dataset of cartoon faces, drawn entirely by code,
plus the MACHINERY helpers the Mood Machine notebooks use.

Each picture comes from a random seed, so the same number always gives
the same face. Nothing is downloaded, and every picture belongs to
whoever runs the code.
"""
import random

from PIL import Image, ImageDraw

_RESAMPLE = getattr(Image, "Resampling", Image)

CLASSES = ["Happy", "Sad", "Angry", "Surprised", "Sleepy",
           "Winking", "Laughing", "Worried", "Cool", "Neutral"]

BIG = 128          # draw large, then shrink for smooth edges
SIZE = 32          # final picture size in pixels

FACE_COLOURS = [(255, 204, 51), (255, 214, 90), (250, 190, 40), (255, 170, 60),
                (140, 210, 120), (120, 190, 240), (240, 150, 200), (190, 160, 240),
                (255, 140, 110), (120, 220, 210)]
INK = (45, 35, 40)


def _features(name, rng, d, cx, cy, r):
    """Draw eyes, eyebrows and mouth for one expression."""
    j = lambda a, b: rng.uniform(a, b)
    w = max(4, int(r * j(0.08, 0.16)))              # line thickness
    ex = r * j(0.32, 0.40)                          # eye spacing
    ey = cy - r * j(0.18, 0.28)                     # eye height
    er = r * j(0.09, 0.13)                          # eye size
    my = cy + r * j(0.30, 0.40)                     # mouth height
    mw = r * j(0.38, 0.52)                          # mouth width

    def dot(x, y, s=1.0):
        d.ellipse([x - er * s, y - er * s * 1.25, x + er * s, y + er * s * 1.25], fill=INK)

    def closed(x, y, up):                           # an eye drawn as a curve
        box = [x - er * 1.4, y - er * 1.2, x + er * 1.4, y + er * 1.2]
        d.arc(box, 180, 360, fill=INK, width=w) if up else d.arc(box, 0, 180, fill=INK, width=w)

    def brow(x, y, tilt):                           # tilt > 0 means inner end lower
        side = 1 if x > cx else -1
        x1, x2 = x - side * er * 1.8, x + side * er * 1.8
        y_in, y_out = y + tilt, y - tilt
        d.line([(x1, y_in), (x2, y_out)], fill=INK, width=w)

    def smile(depth):                               # depth > 0 smile, < 0 frown
        if depth > 0:
            top = my - depth
            box = [cx - mw, top - depth, cx + mw, top + depth]
            d.arc(box, 20, 160, fill=INK, width=w)
        else:
            box = [cx - mw, my - abs(depth) * 0.2, cx + mw, my + abs(depth) * 1.8]
            d.arc(box, 200, 340, fill=INK, width=w)

    L, R = cx - ex, cx + ex
    if name == "Happy":
        dot(L, ey); dot(R, ey); smile(r * j(0.22, 0.30))
    elif name == "Sad":
        dot(L, ey); dot(R, ey); smile(-r * j(0.20, 0.28))
        if rng.random() < 0.5:                      # sometimes a tear
            tx = L - er * 0.2
            d.polygon([(tx, ey + er * 1.6), (tx - er, ey + er * 3.4), (tx + er, ey + er * 3.4)], fill=(80, 150, 230))
            d.ellipse([tx - er, ey + er * 2.6, tx + er, ey + er * 4.2], fill=(80, 150, 230))
    elif name == "Angry":
        dot(L, ey + er * 0.6); dot(R, ey + er * 0.6)
        t = r * j(0.10, 0.16)
        brow(L, ey - er * 1.6, t); brow(R, ey - er * 1.6, t)
        smile(-r * j(0.10, 0.16))
    elif name == "Surprised":
        for x in (L, R):
            s = j(1.5, 1.9)
            d.ellipse([x - er * s, ey - er * s * 1.2, x + er * s, ey + er * s * 1.2], fill=(255, 255, 255), outline=INK, width=w)
            dot(x, ey, 0.6)
        o = r * j(0.13, 0.19)
        d.ellipse([cx - o, my - o * 1.3, cx + o, my + o * 1.1], fill=INK)
    elif name == "Sleepy":
        closed(L, ey, up=False); closed(R, ey, up=False)
        d.line([(cx - mw * 0.35, my), (cx + mw * 0.35, my)], fill=INK, width=w)
    elif name == "Winking":
        wink_left = rng.random() < 0.5
        if wink_left:
            closed(L, ey, up=True); dot(R, ey)
        else:
            dot(L, ey); closed(R, ey, up=True)
        smile(r * j(0.20, 0.28))
    elif name == "Laughing":
        closed(L, ey, up=True); closed(R, ey, up=True)
        h = r * j(0.26, 0.34)
        d.chord([cx - mw, my - h, cx + mw, my + h], 0, 180, fill=INK)
        d.chord([cx - mw * 0.55, my + h * 0.35, cx + mw * 0.55, my + h * 0.95], 0, 180, fill=(230, 90, 100))
    elif name == "Worried":
        dot(L, ey + er * 0.4); dot(R, ey + er * 0.4)
        t = -r * j(0.08, 0.13)
        brow(L, ey - er * 1.8, t); brow(R, ey - er * 1.8, t)
        pts = [(cx - mw * 0.8 + i * mw * 0.4, my + (r * 0.05 if i % 2 else -r * 0.05)) for i in range(5)]
        d.line(pts, fill=INK, width=w, joint="curve")
    elif name == "Cool":
        gy, gh, gw = ey, er * j(2.2, 2.8), er * j(2.6, 3.2)
        for x in (L, R):
            d.rounded_rectangle([x - gw, gy - gh / 2, x + gw, gy + gh / 2], radius=int(gh / 3), fill=(25, 25, 35))
        d.line([(L, gy - gh * 0.2), (R, gy - gh * 0.2)], fill=(25, 25, 35), width=w)
        side = rng.choice([-1, 1])                   # a lopsided grin
        box = [cx - mw * 0.8 + side * mw * 0.2, my - r * 0.25, cx + mw * 0.8 + side * mw * 0.2, my + r * 0.05]
        d.arc(box, 20, 160, fill=INK, width=w)
    elif name == "Neutral":
        dot(L, ey); dot(R, ey)
        d.line([(cx - mw * 0.7, my), (cx + mw * 0.7, my)], fill=INK, width=w)


def make_face(index, label=None):
    """Return (picture, label number) for one face. The same index gives the same face."""
    rng = random.Random(index)
    if label is None:
        label = index % len(CLASSES)
    elif not isinstance(label, int) or isinstance(label, bool) or not (0 <= label < len(CLASSES)):
        raise ValueError("label must be a whole number from 0 to " + str(len(CLASSES) - 1) + ", got " + repr(label))
    name = CLASSES[label]

    if rng.random() < 0.3:
        bg = (255, 255, 255)                           # some faces on plain white
    else:
        bg = tuple(rng.randint(205, 255) for _ in range(3))
    face = Image.new("RGBA", (BIG, BIG), (0, 0, 0, 0))
    d = ImageDraw.Draw(face)
    cx, cy = 64, 64
    r = rng.uniform(44, 54)
    squash = rng.uniform(0.92, 1.08)
    colour = rng.choice(FACE_COLOURS)
    d.ellipse([cx - r, cy - r * squash, cx + r, cy + r * squash], fill=colour, outline=INK, width=rng.randint(3, 7))
    if rng.random() < 0.5:                            # rosy cheeks on some faces
        cr = r * 0.12
        for side in (-1, 1):
            x = cx + side * r * 0.55
            d.ellipse([x - cr, cy + r * 0.08 - cr * 0.7, x + cr, cy + r * 0.08 + cr * 0.7], fill=(240, 120, 120, 120))
    _features(name, rng, d, cx, cy, r)

    # tilt, shrink and move the face a little
    face = face.rotate(rng.uniform(-10, 10), resample=_RESAMPLE.BICUBIC)
    s = rng.uniform(0.85, 1.0)
    face = face.resize((int(BIG * s), int(BIG * s)), _RESAMPLE.BICUBIC)
    canvas = Image.new("RGB", (BIG, BIG), bg)
    off = (BIG - face.size[0]) // 2
    canvas.paste(face, (off + rng.randint(-4, 4), off + rng.randint(-4, 4)), face)
    return canvas.resize((SIZE, SIZE), _RESAMPLE.LANCZOS), label


# ---------------------------------------------------------------------------
# MACHINERY
# Everything below is used by the notebooks so you can focus on one idea at a
# time. You don't need to read it to do the course. Each helper is opened up
# in a later session, and you're welcome to read it any time you're curious.
# ---------------------------------------------------------------------------

import torch
from torch import nn
from torch.utils.data import Dataset

TEST_SEED = 1_000_000      # test faces start here, far away from training faces
NEW_SEED = 5_000_000       # "brand-new" faces for trying out a machine


def as_numbers(picture):
    """Turn a picture into a tensor of shape (3, rows, columns), every number from 0 to 1 (Session 2)."""
    if isinstance(picture, torch.Tensor):
        return picture.float()
    numbers = torch.tensor(list(picture.convert("RGB").getdata()), dtype=torch.float32)
    numbers = numbers.reshape(picture.size[1], picture.size[0], 3).permute(2, 0, 1)
    return numbers / 255


def get_ready(picture):
    """Turn a picture into numbers ready for a machine (Session 6).

    as_numbers gives numbers from 0 to 1; this then centres them round 0,
    so every number is from -1 to 1."""
    if isinstance(picture, torch.Tensor):
        return picture.float()
    return (as_numbers(picture) - 0.5) / 0.5


def _drawable(picture):
    """Whatever we're given, return something plt.imshow can draw."""
    if not isinstance(picture, torch.Tensor):
        return picture
    p = picture.detach().cpu().float()
    if p.dim() == 4:
        p = p[0]
    if p.min() < 0:              # a tensor that has been through get_ready
        p = p * 0.5 + 0.5
    return p.clamp(0, 1).permute(1, 2, 0)   # colour last, the order imshow wants


def show(picture, title=None):
    """Draw one picture: a face from make_face, or a tensor of shape (3, rows, columns)."""
    import matplotlib.pyplot as plt
    plt.figure(figsize=(2.4, 2.4))
    plt.imshow(_drawable(picture), interpolation="nearest")
    if title:
        plt.title(title)
    plt.axis("off")
    plt.show()


def show_faces(how_many=10, first_seed=0):
    """Draw faces from make_face, with each face's mood above it."""
    import matplotlib.pyplot as plt
    cols = min(how_many, 5)
    rows = (how_many + cols - 1) // cols
    plt.figure(figsize=(2 * cols, 2.2 * rows))
    for i in range(how_many):
        picture, mood = make_face(first_seed + i)
        plt.subplot(rows, cols, i + 1)
        plt.imshow(picture)
        plt.title(CLASSES[mood], fontsize=10)
        plt.axis("off")
    plt.show()


def show_batch(faces, moods, guesses=None, how_many=10):
    """Draw faces from a batch. With guesses, the title is the guess: green if right, red if wrong."""
    import matplotlib.pyplot as plt
    how_many = min(how_many, len(faces))
    cols = min(how_many, 5)
    rows = (how_many + cols - 1) // cols
    plt.figure(figsize=(2 * cols, 2.2 * rows))
    for i in range(how_many):
        plt.subplot(rows, cols, i + 1)
        plt.imshow(_drawable(faces[i]))
        mood = int(moods[i])
        if guesses is None:
            plt.title(CLASSES[mood], fontsize=10)
        else:
            guess = int(guesses[i])
            plt.title(CLASSES[guess], fontsize=10, color="green" if guess == mood else "red")
        plt.axis("off")
    plt.show()


class _Faces(Dataset):
    """A pile of faces, each already through get_ready. Opened up on the Olympiad page."""

    def __init__(self, how_many, first_seed):
        self.items = []
        for seed in range(first_seed, first_seed + how_many):
            picture, mood = make_face(seed)
            self.items.append((get_ready(picture), mood))

    def __len__(self):
        return len(self.items)

    def __getitem__(self, i):
        return self.items[i]


def get_faces(how_many, first_seed=0):
    """Make a pile of faces, ready for a machine. The same seeds always give the same faces."""
    if how_many >= 2000:
        print("Drawing", how_many, "faces... (a few seconds per thousand)")
    return _Faces(how_many, first_seed)


def mood_net(hidden=256):
    """The Mood Machine's layers (Session 7)."""
    return nn.Sequential(
        nn.Flatten(),
        nn.Linear(3 * 32 * 32, hidden), nn.ReLU(),
        nn.Linear(hidden, 128), nn.ReLU(),
        nn.Linear(128, 10),
    )


def check_accuracy(machine, faces):
    """The percentage of faces the machine gets right (Session 8)."""
    from torch.utils.data import DataLoader
    machine.eval()
    right = 0
    with torch.no_grad():
        for batch, moods in DataLoader(faces, batch_size=256):
            right += (machine(batch).argmax(dim=1) == moods).sum().item()
    machine.train()
    return round(100 * right / len(faces), 1)


def _train(machine, faces, epochs, learning_rate=0.001, report=None):
    """The five-step training loop from Session 8."""
    from torch.utils.data import DataLoader
    loader = DataLoader(faces, batch_size=64, shuffle=True)
    loss_fn = nn.CrossEntropyLoss()
    optimiser = torch.optim.Adam(machine.parameters(), lr=learning_rate)
    for epoch in range(1, epochs + 1):
        machine.train()
        for batch, moods in loader:
            optimiser.zero_grad()                 # 1. clear old blame
            guesses = machine(batch)              # 2. guess
            loss = loss_fn(guesses, moods)        # 3. how wrong?
            loss.backward()                       # 4. find the blame
            optimiser.step()                      # 5. nudge the knobs
        if report:
            report(epoch)
    return machine


def _bar(percent):
    return "#" * int(percent / 5) + "." * (20 - int(percent / 5))


def quick_machine(how_many=8000, epochs=10):
    """Make 8,000 faces, build a Mood Machine and train it for 10 rounds, reporting as it goes (Session 1).

    You will build every part of this yourself by Session 8."""
    torch.manual_seed(1)
    training = get_faces(how_many, first_seed=0)
    checking = get_faces(500, first_seed=TEST_SEED)
    machine = mood_net()
    start = check_accuracy(machine, checking)
    print("Before training:", _bar(start), start, "% right (just guessing)")

    def report(epoch):
        score = check_accuracy(machine, checking)
        print("Round", str(epoch).rjust(2), "       ", _bar(score), score, "% right")

    _train(machine, training, epochs, report=report)
    print("Done. Scores are on 500 faces the machine has never seen.")
    return machine


def read_mood(machine, picture):
    """The machine's guess for one picture, and how sure it is: ("Happy", 0.93)."""
    x = get_ready(picture)
    if x.dim() == 3:
        x = x.unsqueeze(0)                     # a batch of one face
    machine.eval()
    with torch.no_grad():
        chances = torch.softmax(machine(x), dim=1)[0]
    best = chances.argmax().item()
    return CLASSES[best], round(chances[best].item(), 2)


def scores_for(machine, picture):
    """The machine's ten scores for one picture, one per mood (Session 3)."""
    x = get_ready(picture).unsqueeze(0)
    machine.eval()
    with torch.no_grad():
        return machine(x)[0]


def show_guesses(machine, how_many=10, first_seed=NEW_SEED):
    """Brand-new faces with the machine's guesses: green if right, red if wrong."""
    import matplotlib.pyplot as plt
    cols = min(how_many, 5)
    rows = (how_many + cols - 1) // cols
    plt.figure(figsize=(2 * cols, 2.4 * rows))
    for i in range(how_many):
        picture, mood = make_face(first_seed + i)
        guess, sure = read_mood(machine, picture)
        plt.subplot(rows, cols, i + 1)
        plt.imshow(picture)
        plt.title(guess + " " + str(round(100 * sure)) + "%", fontsize=10,
                  color="green" if guess == CLASSES[mood] else "red")
        plt.axis("off")
    plt.show()


def count_knobs(machine):
    """How many numbers the machine can learn: every weight and every bias (Session 7)."""
    return sum(p.numel() for p in machine.parameters())


def plot_function(f, start=-4, end=4, title=None):
    """Draw f(x) for x from start to end (Session 3)."""
    import matplotlib.pyplot as plt
    xs = torch.linspace(start, end, 200)
    plt.figure(figsize=(4, 3))
    plt.plot(xs, f(xs))
    plt.axhline(0, color="grey", linewidth=0.8)
    plt.axvline(0, color="grey", linewidth=0.8)
    plt.xlabel("input")
    plt.ylabel("output")
    if title:
        plt.title(title)
    plt.grid(alpha=0.3)
    plt.show()


def plot_fit(xs, ys, w=None, b=None, xlabel="drop height (m)", ylabel="bounce height (m)"):
    """Your measurements as dots and, if you give w and b, the line y = w * x + b
    with each error drawn in red (Session 4)."""
    import matplotlib.pyplot as plt
    xs = torch.as_tensor(xs, dtype=torch.float32).detach()
    ys = torch.as_tensor(ys, dtype=torch.float32).detach()
    plt.figure(figsize=(5, 3.5))
    plt.scatter(xs, ys, label="measured", zorder=3)
    if w is not None and b is not None:
        w = float(torch.as_tensor(w).detach())    # works for numbers and for knobs PyTorch is tracking
        b = float(torch.as_tensor(b).detach())
        line_x = torch.linspace(0, float(xs.max()) * 1.1, 50)
        plt.plot(line_x, w * line_x + b, label="the model's guesses")
        for x, y in zip(xs.tolist(), ys.tolist()):
            plt.plot([x, x], [y, w * x + b], color="red", alpha=0.6)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()


def step_downhill(knobs, learning_rate):
    """Nudge every knob a small step downhill, then clear its gradient (Session 5)."""
    with torch.no_grad():                 # this change isn't part of the maths to learn from
        for knob in knobs:
            knob -= learning_rate * knob.grad
            knob.grad.zero_()             # wipe the old blame ready for the next step


def save_mood_machine(machine, name="mood_machine.pth"):
    """Save the machine's learned numbers in a file (Session 8)."""
    torch.save(machine.state_dict(), name)
    print("Saved as", name)


def load_mood_machine(name="mood_machine.pth"):
    """Rebuild a Mood Machine and load the numbers it learned (Session 10)."""
    import os
    if not os.path.exists(name):
        raise FileNotFoundError(name + " isn't in this folder. Train and save a machine in Session 8, or ask your teacher for a copy.")
    numbers = torch.load(name, weights_only=True)
    machine = mood_net(hidden=numbers["1.weight"].shape[0])
    machine.load_state_dict(numbers)
    machine.eval()
    return machine


def read_drawing(machine, filename):
    """Read a picture file you drew: ("Sad", 0.71). Transparent backgrounds become white."""
    from PIL import Image
    img = Image.open(filename)
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        rgba = img.convert("RGBA")
        white = Image.new("RGB", rgba.size, (255, 255, 255))
        white.paste(rgba, mask=rgba.split()[3])
        img = white
    return read_mood(machine, img.convert("RGB").resize((SIZE, SIZE), _RESAMPLE.LANCZOS))


def split_faces(training=10000, validation=2000, test=3000):
    """Three separate piles of faces (Session 11). No face is in more than one pile."""
    return (get_faces(training, first_seed=0),
            get_faces(validation, first_seed=training),
            get_faces(test, first_seed=TEST_SEED))


def train_mood_machine(training, validation, hidden=256, learning_rate=0.001, epochs=3,
                       how_many=None, seed=1, report_every=1):
    """Build and train a machine, printing both scores after every epoch (Sessions 11 and 12)."""
    from torch.utils.data import Subset
    if how_many is not None:
        training = Subset(training, range(min(how_many, len(training))))
    torch.manual_seed(seed)
    machine = mood_net(hidden)

    def report(epoch):
        if epoch % report_every == 0 or epoch == epochs:
            print("Epoch", str(epoch).rjust(2), "  training", str(check_accuracy(machine, training)).rjust(5),
                  "%   validation", str(check_accuracy(machine, validation)).rjust(5), "%")

    return _train(machine, training, epochs, learning_rate, report)


def mood_report(machine, faces, mix_ups=3):
    """How often the machine gets each mood right, and its most common mix-ups (Session 10)."""
    from collections import Counter
    from torch.utils.data import DataLoader
    right = Counter()
    total = Counter()
    mixed = Counter()
    machine.eval()
    with torch.no_grad():
        for batch, moods in DataLoader(faces, batch_size=256):
            guesses = machine(batch).argmax(dim=1)
            for real, guess in zip(moods.tolist(), guesses.tolist()):
                total[real] += 1
                if real == guess:
                    right[real] += 1
                else:
                    mixed[(real, guess)] += 1
    for i, name in enumerate(CLASSES):
        if total[i]:
            print(name.ljust(10), str(round(100 * right[i] / total[i])).rjust(3), "% right")
    print("Most common mix-ups:")
    for (real, guess), count in mixed.most_common(mix_ups):
        print("  ", CLASSES[real], "read as", CLASSES[guess], count, "times")


def upside_down(faces):
    """The same faces, turned upside down (Session 10)."""
    return [(torch.flip(face, dims=[1]), mood) for face, mood in faces]
