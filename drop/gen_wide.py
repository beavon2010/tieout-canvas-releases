# 40-column made-up AP/GL extract with awkward values: commas, colons, quotes, semicolons, blanks,
# two date formats, leading zeros, bracket negatives, mixed number/text columns, TRUE/FALSE, times, a few line breaks.
# usage: gen_wide.py ROWS out.csv   |   gen_wide.py ROWS out.xlsx
import sys, random, csv, datetime
N = int(sys.argv[1]); OUT = sys.argv[2]
R = random.Random(2026)
H = ["Row ID","Entity","Dept","Account","Account Name","PostDate","DocDate","Period","Post Time","Amount",
     "Debit","Credit","Qty","Rate","Pct","Currency","FX","Vendor","Vendor ID","Invoice",
     "PO","Status","Memo","Region","Cost Center","Project","Approved","Approver","Phone","Ref Value",
     "Tax","Discount","DueDate","Days Late","Category","Subcategory","Tags","Note","Score","Updated"]
ENT = ["E%02d" % i for i in range(1, 13)]
DEP = ["Laboratory", "Imaging", "Surgery", "Facilities", "Pharmacy", "Emergency", " Laboratory", "imaging ", "Surgery"]
ACC = [("5001", "Supplies, Medical"), ("6100", "Rent: Building A"), ("6200", "Utilities"), ("7000", "Travel; Meals"), ("1010", 'Cash "Operating"')]
VEN = ["Acme Supply", "Birch Medical, Inc.", "Cedar Linen", 'Delta "IT" Services', "Evergreen: Foods", "Fox & Sons"]
REG = ["West", "East", "South", "North"]
CAT = [("Supplies", "Gloves"), ("Supplies", "Syringes"), ("Services", "Cleaning"), ("Services", "IT"), ("Rent", "Office")]
STAT = ["Paid", "Paid", "Open", "Open", "Void", ""]
base = datetime.date(2026, 1, 1)
def row(i):
    d = base + datetime.timedelta(days=R.randrange(0, 334)); dd = d + datetime.timedelta(days=R.randrange(0, 20))
    ac, an = R.choice(ACC); amt = round(R.uniform(-2000, 25000), 2); deb = amt if amt > 0 else 0; cre = -amt if amt < 0 else 0
    v = R.randrange(len(VEN)); cat, sub = R.choice(CAT); due = "" if R.random() < .1 else (d + datetime.timedelta(days=30)).isoformat()
    acct = ("00" + ac) if R.random() < .2 else ac
    po = "N/A" if R.random() < .15 else str(R.randrange(100000, 999999))
    rv = R.random(); refv = "N/A" if rv < .1 else ("(%s)" % format(R.uniform(1, 900), ",.2f") if rv < .3 else format(R.uniform(1, 9000), ",.2f"))
    memo = R.choice(["Paid: net 30", "Re: PO, see note", 'Vendor said "ok"', "Accrual; reverse next month", "Time 10:45 call", ""])
    note = "Line one\nLine two" if R.random() < .002 else R.choice(["", "ok", "see memo, again"])
    return [i, R.choice(ENT), R.choice(DEP), acct, an, d.isoformat(), "%d/%d/%d" % (dd.month, dd.day, dd.year), d.strftime("%Y-%m"),
            "%02d:%02d:%02d" % (R.randrange(24), R.randrange(60), R.randrange(60)), amt, deb, cre, R.randrange(1, 50), round(R.uniform(.5, 2), 4),
            "%.1f%%" % R.uniform(0, 100), R.choice(["USD", "USD", "CAD"]), round(R.uniform(.7, 1.4), 6), VEN[v], "V-%05d" % (v * 17 + 3),
            "INV-2026-%06d" % R.randrange(1, N // 2 + 2), po, R.choice(STAT), memo, R.choice(REG), "%04d" % R.randrange(1, 60),
            "PRJ:%d:%s%d" % (d.year, R.choice("ABC"), R.randrange(1, 9)), R.choice(["TRUE", "FALSE"]), "user%d@example.com" % R.randrange(1, 40),
            "(406) 555-%04d" % R.randrange(10000), refv, round(amt * .07, 2), "" if R.random() < .4 else round(R.uniform(0, 50), 2), due,
            R.randrange(-10, 90), cat, sub, ";".join(R.sample(["urgent", "capex", "recurring", "review", "q4"], R.randrange(1, 4))), note,
            round(R.uniform(0, 100), 3), "%s %02d:%02d:%02d" % (d.isoformat(), R.randrange(24), R.randrange(60), R.randrange(60))]
if OUT.endswith(".xlsx"):
    from openpyxl import Workbook
    wb = Workbook(write_only=True); ws = wb.create_sheet("Data"); ws.append(H)
    for i in range(1, N + 1): ws.append(row(i))
    wb.save(OUT)
else:
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(H)
        for i in range(1, N + 1): w.writerow(row(i))
print("ok", N, OUT)
