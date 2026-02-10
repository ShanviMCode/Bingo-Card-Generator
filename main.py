import random
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import pink, black, white, HexColor

songs = list(set([
    "Maa meri maa pyari maa mumma", "Hauli Hauli", "Balam Pichkari", "Badri Ki Dulhania",
    "What Jhumka", "Sauda Khara Khara", "Achha to hum chalte hai", "Holi Khele Raghuveera",
    "Namo Namo Ji Shankara", "Yeh Sham Mastani", "Tere Bina Zindagi Se Koi",
    "Dekha ek Khwab", "Pal Pal Dil Ke Paas", "Ajib Dastan Hai Ye", "Abhi Na Jao Chordke",
    "Hai Apna Dil to awaara", "Tal Mile Nadi ke jal mai", "ek pyaar ka nagma hai",
    "Bum Bum Bole", "Sapphire", "Abhi toh party shuru hui hai", "Kesariya", "Raajhana",
    "Kamariya", "Kala Chashma", "Dholida (Gangubai Kathiawadi)", "Khoobsurat (Stree 2)",
    "Makhna", "Chaiyaan Chaiyaan", "Its the time to disco", "Maahi Ve", "Bole Chudiyaan",
    "Maiyaan Yashoda", "Chaleya (Jawaan)", "Seniorita (ZNMD)", "Gallan Goodiyan",
    "Sweetheart", "Apna bana le piya (Bhediya)", "Jag Ghoomeya (Sultan)",
    "London Thumakada (Queen)", "Pani Da Rang (Vicky Donor)", "Sooraj Dooba Hain (Roy)",
    "Raabta (Agent Vinod)", "Main Rang Sharbaton (PPNH)", "I love my India (Pardes)",
    "Chak De India", "Maa Tujhe Salaam (Vande Mataram)", "Ae Mere Watan Ke Logon",
    "Ae Watan (Raazi)", "Lehra Do (83)", "Rang De Basanti", "Aisa Des Hai Mera",
    "Des Rangila (Fanaa)", "Lakshya", "Teri Mitti (Kesari)", "Bharat Humko Jaan Se Pyara Hai",
    "Shaabashiyan (Mission Mangal)", "Nani Teri Morni Ko", "Lakdi Ki Kathi",
    "Dadi Amma Maan Jao", "Chanda Hai Tu"
]))

def draw_wrapped_centered_text(c, text, x, y, width, height, line_height=12):
    words = text.split()
    line = ""
    lines = []
    for word in words:
        if c.stringWidth(line + " " + word, "Helvetica", 10) < width-10:
            line += " " + word
        else:
            lines.append(line.strip())
            line = word
    lines.append(line.strip())

    total_height = len(lines) * line_height
    start_y = y + (height - total_height) / 2 + line_height

    for i, l in enumerate(lines):
        c.drawCentredString(x + width / 2, start_y - i * line_height, l)

def draw_bingo_card(c, card_number, song_list):
    grid_size = 5
    cell_size = 90
    margin_x = 60
    start_y = 580

    c.setFillColor(HexColor("#ffeef5"))
    c.rect(0, 0, 612, 792, fill=1, stroke=0)

    selected = random.sample(song_list, 24)
    song_iter = iter(selected)

    for row in range(grid_size):
        for col in range(grid_size):
            x = margin_x + col * cell_size
            y = start_y - row * cell_size
            c.setFillColor(white)
            c.setStrokeColor(pink)
            c.setLineWidth(5)  # double thickness
            c.rect(x, y, cell_size, cell_size, fill=1, stroke=1)

            if row == 0:
                c.setFont("Helvetica-Bold", 28)
                c.setFillColor(pink)
                c.drawCentredString(x + cell_size / 2, y + cell_size / 2 - 10, "BINGO"[col])
            elif row == 2 and col == 2:
                c.setFont("Helvetica-Bold", 20)
                c.setFillColor(pink)
                c.drawCentredString(x + cell_size / 2, y + cell_size / 2 - 10, "Free")
            else:
                c.setFont("Helvetica", 10)
                c.setFillColor(black)
                song = next(song_iter)
                draw_wrapped_centered_text(c, song, x, y, cell_size, cell_size)

    c.setFont("Helvetica", 10)
    c.setFillColor(black)
    c.drawRightString(550, 30, f"Card {card_number}")

def generate_bingo_cards():
    c = canvas.Canvas("bingo_cards.pdf", pagesize=letter)
    for i in range(1, 81):
        draw_bingo_card(c, i, songs)
        c.showPage()
    c.save()
    print("🩷 Your 80 bingo cards are ready in 'bingo_cards.pdf' 🩷")

generate_bingo_cards()
