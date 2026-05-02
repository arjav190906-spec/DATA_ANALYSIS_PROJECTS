# ============================================================
# PROJECT 4: ER Diagram using Matplotlib (No Graphviz Needed)
# ============================================================

import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Create figure
fig, ax = plt.subplots(figsize=(12, 7))

# ---------- Function to draw shapes ----------
def draw_entity(x, y, text):
    """Draw a rectangle (Entity)"""
    rect = patches.Rectangle((x, y), 2, 1, linewidth=2,
                              edgecolor="black", facecolor="lightblue")
    ax.add_patch(rect)
    ax.text(x + 1, y + 0.5, text, ha="center", va="center",
            fontsize=12, fontweight="bold")

def draw_relationship(x, y, text):
    """Draw a diamond (Relationship)"""
    diamond = patches.Polygon([(x, y+0.5), (x+1, y+1), (x+2, y+0.5), (x+1, y)],
                               linewidth=2, edgecolor="black", facecolor="lightpink")
    ax.add_patch(diamond)
    ax.text(x + 1, y + 0.5, text, ha="center", va="center", fontsize=10)

def draw_line(x1, y1, x2, y2, label=""):
    """Draw a connecting line with optional label"""
    ax.plot([x1, x2], [y1, y2], "k-", linewidth=1.5)
    if label:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.15, label,
                fontsize=11, fontweight="bold", color="darkred")

# ---------- Draw Entities ----------
draw_entity(0, 3, "Customer")
draw_entity(6, 3, "Order")
draw_entity(12, 3, "Book")

# ---------- Draw Relationships ----------
draw_relationship(3, 3, "Places")
draw_relationship(9, 3, "Contains")

# ---------- Connect with Lines ----------
draw_line(2, 3.5, 3, 3.5, "1")        # Customer → Places
draw_line(5, 3.5, 6, 3.5, "M")        # Places → Order
draw_line(8, 3.5, 9, 3.5, "M")        # Order → Contains
draw_line(11, 3.5, 12, 3.5, "N")      # Contains → Book

# ---------- Style ----------
ax.set_xlim(-1, 15)
ax.set_ylim(1, 6)
ax.set_aspect("equal")
ax.axis("off")
plt.title("ER Diagram — Online Bookstore", fontsize=16, fontweight="bold")
plt.tight_layout()
plt.savefig("er_diagram.png", dpi=150)
plt.show()

print("✅ ER Diagram created → er_diagram.png")