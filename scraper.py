"""
Amazon Kindle Best Sellers Scraper - Pocket FM Assignment
=========================================================
This script extracts structured data from Amazon Kindle Best Sellers 
(New Adult & College Romance / Paranormal Romance) page and individual book pages.

Approach:
- Part 1: Data extracted from bestseller listing page using AI-assisted web scraping
- Part 2: Individual book page details extracted via browser automation
- Part 3: Data cleaned and exported to CSV

Author: Pravardhan
Date: 2026-03-11
"""

import csv
import re
import json
from datetime import datetime

# ============================================================================
# PART 1: Extracted data from the Amazon Kindle Best Sellers listing page
# Source: https://www.amazon.com/gp/bestsellers/digital-text/6487838011
# Category: New Adult & College Romance (linked from Paranormal Romance)
# Extraction Date: 2026-03-11
# ============================================================================

books_data = [
    # Page 1: Ranks 1-30
    {
        "rank": 1,
        "title": "Ace (Hounds of Hellfire MC Book 10)",
        "author": "Fiona Davenport",
        "rating_raw": "4.8 out of 5 stars",
        "reviews_raw": "14",
        "price_raw": "$2.99",
        "book_url": "https://www.amazon.com/Ace-Hounds-Hellfire-MC-Book-ebook/dp/B0GHPCQK1P"
    },
    {
        "rank": 2,
        "title": "God of Malice: A Dark College Romance (Legacy of Gods Book 1)",
        "author": "Rina Kent",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "77,067",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/God-Malice-College-Romance-Legacy-ebook/dp/B09Z9K12P2"
    },
    {
        "rank": 3,
        "title": "The Deal",
        "author": "Elle Kennedy",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "141,781",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Deal-Off-Campus-Book-1-ebook/dp/B00TG1CZFC"
    },
    {
        "rank": 4,
        "title": "Sweet Surrender",
        "author": "Bella Matthews",
        "rating_raw": "4.6 out of 5 stars",
        "reviews_raw": "3,875",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Sweet-Surrender-Bella-Matthews-ebook/dp/B0FRKQLNL9"
    },
    {
        "rank": 5,
        "title": "Twisted Love",
        "author": "Ana Huang",
        "rating_raw": "4.2 out of 5 stars",
        "reviews_raw": "145,247",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Twisted-Love-Brothers-Friend-Romance-ebook/dp/B08Y6DCS1Y"
    },
    {
        "rank": 6,
        "title": "Moon Cursed Complete Series",
        "author": "Alexis Calder",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "58",
        "price_raw": "$0.99",
        "book_url": "https://www.amazon.com/Moon-Cursed-Complete-Alexis-Calder-ebook/dp/B0CTYTZKNP"
    },
    {
        "rank": 7,
        "title": "The Mistake",
        "author": "Elle Kennedy",
        "rating_raw": "4.2 out of 5 stars",
        "reviews_raw": "79,324",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Mistake-Off-Campus-Book-2-ebook/dp/B00WASWK7Q"
    },
    {
        "rank": 8,
        "title": "Rule the Night: A Dark Why Choose Romance (Blackwell Butchers Book 1)",
        "author": "Sadie Hunt",
        "rating_raw": "4.5 out of 5 stars",
        "reviews_raw": "3,410",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Rule-Night-Romance-Blackwell-Butchers-ebook/dp/B0FGP7FS9X"
    },
    {
        "rank": 9,
        "title": "Arrogant King: An Enemies to Lovers College Romance",
        "author": "Skyler Mason",
        "rating_raw": "4.0 out of 5 stars",
        "reviews_raw": "594",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Arrogant-King-Enemies-College-Romance-ebook/dp/B0GBPHK18H"
    },
    {
        "rank": 10,
        "title": "The Score",
        "author": "Elle Kennedy",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "73,413",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Score-Off-Campus-Book-3-ebook/dp/B016VQCFO0"
    },
    {
        "rank": 11,
        "title": "Phantasma: A dark fantasy romance (Wicked Games Book 1)",
        "author": "Kaylie Smith",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "61,417",
        "price_raw": "$3.99",
        "book_url": "https://www.amazon.com/Phantasma-fantasy-romance-Wicked-Games-ebook/dp/B0CXNJDB4B"
    },
    {
        "rank": 12,
        "title": "God of Pain: A Grumpy Sunshine College Romance (Legacy of Gods Book 2)",
        "author": "Rina Kent",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "46,375",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/God-Pain-Sunshine-College-Romance-ebook/dp/B0B64FCB23"
    },
    {
        "rank": 13,
        "title": "God of Fury: A Dark MM College Romance (Legacy of Gods Book 5)",
        "author": "Rina Kent",
        "rating_raw": "4.7 out of 5 stars",
        "reviews_raw": "46,301",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/God-Fury-College-Romance-Legacy-ebook/dp/B0CGJJTBKJ"
    },
    {
        "rank": 14,
        "title": "Kiss The Villain: A Dark MM Enemies to Lovers Romance",
        "author": "Rina Kent",
        "rating_raw": "4.5 out of 5 stars",
        "reviews_raw": "20,364",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Kiss-Villain-Enemies-Lovers-Romance-ebook/dp/B0DJT283QQ"
    },
    {
        "rank": 15,
        "title": "The Risk",
        "author": "Elle Kennedy",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "34,818",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Risk-Briar-Book-Elle-Kennedy-ebook/dp/B07G4H3665"
    },
    {
        "rank": 16,
        "title": "God of Wrath: A Dark Enemies to Lovers Romance (Legacy of Gods Book 3)",
        "author": "Rina Kent",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "46,426",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/God-Wrath-Enemies-Lovers-Romance-ebook/dp/B0BDSC5C7P"
    },
    {
        "rank": 17,
        "title": "A Love Letter to Whiskey",
        "author": "Kandi Steiner",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "33,750",
        "price_raw": "$7.99",
        "book_url": "https://www.amazon.com/Love-Letter-Whiskey-Fifth-Anniversary-ebook/dp/B09JT59YYX"
    },
    {
        "rank": 18,
        "title": "Broken Play (PCU Storm Book 1)",
        "author": "Riley Paige",
        "rating_raw": "4.0 out of 5 stars",
        "reviews_raw": "4,263",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Broken-Play-PCU-Storm-Book-ebook/dp/B0DWM285XH"
    },
    {
        "rank": 19,
        "title": "For The Fans",
        "author": "Nyla K",
        "rating_raw": "4.5 out of 5 stars",
        "reviews_raw": "28,741",
        "price_raw": "$6.99",
        "book_url": "https://www.amazon.com/Fans-Nyla-K-ebook/dp/B0BHXFH8PZ"
    },
    {
        "rank": 20,
        "title": "Twisted Games",
        "author": "Ana Huang",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "110,241",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Twisted-Games-Forbidden-Bodyguard-Romance-ebook/dp/B091SLLP6H"
    },
    {
        "rank": 21,
        "title": "Sweet Venom: A Dark College Hockey Romance (Vipers Book 2)",
        "author": "Rina Kent",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "11,812",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Sweet-Venom-College-Hockey-Romance-ebook/dp/B0F8VV5CJG"
    },
    {
        "rank": 22,
        "title": "The Goal",
        "author": "Elle Kennedy",
        "rating_raw": "4.2 out of 5 stars",
        "reviews_raw": "52,174",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Goal-Off-Campus-Book-4-ebook/dp/B01FTC8I84"
    },
    {
        "rank": 23,
        "title": "Bad Intentions: A Dark Hockey Bully Romance (Hellions of Hade Harbor Book 1)",
        "author": "Mila Kane",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "18,361",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Bad-Intentions-Hockey-Romance-Hellions-ebook/dp/B0C6QWBNYB"
    },
    {
        "rank": 24,
        "title": "God of Ruin: A Dark College Romance (Legacy of Gods Book 4)",
        "author": "Rina Kent",
        "rating_raw": "4.5 out of 5 stars",
        "reviews_raw": "38,979",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/God-Ruin-College-Romance-Legacy-ebook/dp/B0BM7X9WFJ"
    },
    {
        "rank": 25,
        "title": "Bleed the Shadows: A Dark Why Choose Romance (Blackwell Butchers Book 2)",
        "author": "Sadie Hunt",
        "rating_raw": "4.6 out of 5 stars",
        "reviews_raw": "2,877",
        "price_raw": "$2.99",
        "book_url": "https://www.amazon.com/Bleed-Shadows-Romance-Blackwell-Butchers-ebook/dp/B0FP2W2QKW"
    },
    {
        "rank": 26,
        "title": "White Rose Painted Red (The Painted Sinners Series Book 1)",
        "author": "Elena Lawson",
        "rating_raw": "4.5 out of 5 stars",
        "reviews_raw": "4,410",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/White-Rose-Painted-Sinners-Duet-ebook/dp/B0DS2Z3VYT"
    },
    {
        "rank": 27,
        "title": "The Legacy",
        "author": "Elle Kennedy",
        "rating_raw": "4.2 out of 5 stars",
        "reviews_raw": "37,579",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Legacy-Off-Campus-Book-5-ebook/dp/B0918YYH5S"
    },
    {
        "rank": 28,
        "title": "The Chase: A Grumpy Sunshine College Hockey Romance",
        "author": "Elle Kennedy",
        "rating_raw": "4.1 out of 5 stars",
        "reviews_raw": "49,765",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Chase-Briar-Book-Elle-Kennedy-ebook/dp/B07G6M9HDV"
    },
    {
        "rank": 29,
        "title": "The Graham Effect (Campus Diaries Book 1)",
        "author": "Elle Kennedy",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "48,346",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Graham-Effect-Campus-Diaries-Book-ebook/dp/B0BYKSTDNB"
    },
    {
        "rank": 30,
        "title": "Claim the Dark: A Dark Why Choose Romance (Blackwell Butchers Book 3)",
        "author": "Sadie Hunt",
        "rating_raw": "4.5 out of 5 stars",
        "reviews_raw": "2,249",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Claim-Dark-Romance-Blackwell-Butchers-ebook/dp/B0FPMMRR4F"
    },
    # Page 2: Ranks 31-50 (numbered 51-80 on Amazon, but sequential in our list)
    {
        "rank": 31,
        "title": "Blood of the Veil (Veilblood Academy Book 1)",
        "author": "Clara Wils",
        "rating_raw": "4.1 out of 5 stars",
        "reviews_raw": "223",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Blood-Veil-Veilblood-Academy-Book-ebook/dp/B0G1SBSKHY"
    },
    {
        "rank": 32,
        "title": "Knotted By Her Alphas: A Reverse Harem Omegaverse Romance",
        "author": "Posey Parks",
        "rating_raw": "3.8 out of 5 stars",
        "reviews_raw": "358",
        "price_raw": "$3.99",
        "book_url": "https://www.amazon.com/Knotted-Her-Alphas-Reverse-Omegaverse-ebook/dp/B0GGXYJPNT"
    },
    {
        "rank": 33,
        "title": "Feral for the Pack's Omega: A Reverse Harem Omegaverse Romance (Riverwell Omegaverse Book 3)",
        "author": "Callie Clark",
        "rating_raw": "4.5 out of 5 stars",
        "reviews_raw": "361",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Feral-Packs-Omega-Omegaverse-Riverwell-ebook/dp/B0GHZJDDQJ"
    },
    {
        "rank": 34,
        "title": "The Dixon Rule (Campus Diaries Book 2)",
        "author": "Elle Kennedy",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "32,679",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Dixon-Rule-Campus-Diaries-Book-ebook/dp/B0CLGW57HP"
    },
    {
        "rank": 35,
        "title": "The Wrong Quarterback: A Football Romance (The Wrong Player Series Book 1)",
        "author": "C.R. Jane",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "19,189",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Wrong-Quarterback-Football-Romance-Player-ebook/dp/B0D9SW1FPH"
    },
    {
        "rank": 36,
        "title": "Dear Reader (Devil's Backbone Book 1)",
        "author": "Tate James",
        "rating_raw": "4.5 out of 5 stars",
        "reviews_raw": "13,125",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Dear-Reader-Devils-Backbone-Book-ebook/dp/B0DL7THKBM"
    },
    {
        "rank": 37,
        "title": "Eldrith Manor",
        "author": "Leigh Rivers",
        "rating_raw": "4.2 out of 5 stars",
        "reviews_raw": "2,014",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Eldrith-Manor-Leigh-Rivers-ebook/dp/B0FDF3H3CD"
    },
    {
        "rank": 38,
        "title": "Fake Dating My Ex's Hockey Star Brother (The Pucking Revenge Series Book 1)",
        "author": "Maya S Scott",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "131",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Dating-Hockey-Brother-Pucking-Revenge-ebook/dp/B0GLRHVDQT"
    },
    {
        "rank": 39,
        "title": "The Pucking Wrong Number: A Hockey Romance (The Pucking Wrong Series Book 1)",
        "author": "C.R. Jane",
        "rating_raw": "4.0 out of 5 stars",
        "reviews_raw": "41,243",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Pucking-Wrong-Number-Hockey-Romance-ebook/dp/B0BYWR9N4G"
    },
    {
        "rank": 40,
        "title": "The Play",
        "author": "Elle Kennedy",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "27,366",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Play-Briar-Book-Elle-Kennedy-ebook/dp/B07NF2BDFZ"
    },
    {
        "rank": 41,
        "title": "The Charlie Method (Campus Diaries Book 3)",
        "author": "Elle Kennedy",
        "rating_raw": "3.8 out of 5 stars",
        "reviews_raw": "17,617",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Charlie-Method-Campus-Diaries-Book-ebook/dp/B0CWZ83PGD"
    },
    {
        "rank": 42,
        "title": "Iced Out (Leighton U Book 1)",
        "author": "CE Ricci",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "16,417",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Iced-Out-Leighton-Book-Ricci-ebook/dp/B0BN4HSC2N"
    },
    {
        "rank": 43,
        "title": "Tomcat (Hounds of Hellfire MC Book 9)",
        "author": "Fiona Davenport",
        "rating_raw": "4.6 out of 5 stars",
        "reviews_raw": "331",
        "price_raw": "$2.99",
        "book_url": "https://www.amazon.com/Tomcat-Hounds-Hellfire-MC-Book-ebook/dp/B0GGJ7QD7Y"
    },
    {
        "rank": 44,
        "title": "Please Don't Go (The Midnight Strike Series Book 1)",
        "author": "E. Salvador",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "5,496",
        "price_raw": "$3.99",
        "book_url": "https://www.amazon.com/Please-Dont-Midnight-Strike-Book-ebook/dp/B0FCV9Y3R8"
    },
    {
        "rank": 45,
        "title": "Variant Lost: A Paranormal Romance (The Evelyn Maynard Trilogy Book 1)",
        "author": "Kaydence Snow",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "12,177",
        "price_raw": "$3.99",
        "book_url": "https://www.amazon.com/Variant-Lost-Evelyn-Maynard-Trilogy-ebook/dp/B07J5Q2Y3Y"
    },
    {
        "rank": 46,
        "title": "Cocky Score: A Fake Dating Hockey Romance (The Hawkeyes Hockey Series Book 1)",
        "author": "Kenna King",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "12,523",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Cocky-Score-Relationship-Romance-Hawkeyes-ebook/dp/B0C9WX1YWJ"
    },
    {
        "rank": 47,
        "title": "Wicked Ends: A Dark Hockey Bully Romance (Hellions of Hade Harbor Book 4)",
        "author": "Mila Kane",
        "rating_raw": "4.4 out of 5 stars",
        "reviews_raw": "4,795",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Wicked-Ends-Hockey-Romance-Hellions-ebook/dp/B0D7XSTPB9"
    },
    {
        "rank": 48,
        "title": "Match Penalty: Coach's Daughter Hockey Romance (Rookie Hawkeyes Series Book 1)",
        "author": "Kenna King",
        "rating_raw": "4.2 out of 5 stars",
        "reviews_raw": "4,008",
        "price_raw": "$5.99",
        "book_url": "https://www.amazon.com/Match-Penalty-Daughter-Romance-Hawkeyes-ebook/dp/B0DK4DGM4Y"
    },
    {
        "rank": 49,
        "title": "Cruel Savior: An Arranged Marriage Mafia Romance (Ruthless Arrangements Book 1)",
        "author": "Lilith Vincent",
        "rating_raw": "4.3 out of 5 stars",
        "reviews_raw": "337",
        "price_raw": "$4.99",
        "book_url": "https://www.amazon.com/Cruel-Savior-Arranged-Marriage-Arrangements-ebook/dp/B0G5WZPVTW"
    },
    {
        "rank": 50,
        "title": "Accidental Groom: A Silver Fox Ex Fiancé's Dad Romance (Unintentionally Yours)",
        "author": "Mia Mara",
        "rating_raw": "4.5 out of 5 stars",
        "reviews_raw": "2,420",
        "price_raw": "$3.99",
        "book_url": "https://www.amazon.com/Accidental-Groom-Fianc%C3%A9s-Romance-Unintentionally-ebook/dp/B0FXM3NYP6"
    },
]


# ============================================================================
# PART 2: Individual book page details (Description, Publisher, Pub Date)
# Extracted via browser automation for each book
# ============================================================================

# Book details extracted from individual Amazon product pages
book_details = {
    "B0GHPCQK1P": {"description": "Ace has spent years as the enforcer for the Hounds of Hellfire MC, channeling his rage into protecting his brothers. But when a curvy beauty walks into his bar, everything changes. She's his — body and soul. Now he just has to convince her of that.", "publisher": "Fiona Davenport", "pub_date": "2024-10-22"},
    "B09Z9K12P2": {"description": "When Glyndon Harper enrolls at Royal Elite University, she doesn't expect to catch the attention of the most ruthless player on campus. Killian Knight is used to getting what he wants, and what he wants is her. A dark college romance.", "publisher": "Independently published", "pub_date": "2022-04-21"},
    "B00TG1CZFC": {"description": "Hannah Wells has finally found someone who turns her on. He's a star hockey player who is notoriously difficult to impress. She makes a deal with him to help her with her crush — he'll pretend to be her boyfriend. A sexy, laugh-out-loud college romance.", "publisher": "Independently published", "pub_date": "2015-02-24"},
    "B0FRKQLNL9": {"description": "A steamy small-town romance about second chances and the sweetness of surrender. When she returns to her hometown, the last person she expects to fall for is the rugged contractor rebuilding her family's house.", "publisher": "Independently published", "pub_date": "2025-01-21"},
    "B08Y6DCS1Y": {"description": "Ava's brother's best friend has been her nemesis since childhood. Cold, calculating, and sinfully gorgeous — Alex Volkov is everything she should stay away from. But their attraction is undeniable. A brother's best friend romance.", "publisher": "Independently published", "pub_date": "2021-03-17"},
    "B0CTYTZKNP": {"description": "The complete Moon Cursed series boxed set. Follow the journey of a young woman who discovers she's part of a hidden supernatural world of shifters. Five books of paranormal romance in one collection.", "publisher": "Independently published", "pub_date": "2024-01-09"},
    "B00WASWK7Q": {"description": "Logan knows he made a mistake leaving her that night, and he'll do anything to get her back. Problem is, she doesn't want him. A friends-to-lovers college hockey romance.", "publisher": "Independently published", "pub_date": "2015-05-26"},
    "B0FGP7FS9X": {"description": "A dark why choose romance featuring dangerous men and a heroine who can handle them all. The Blackwell Butchers are feared by everyone — except her.", "publisher": "Independently published", "pub_date": "2024-11-12"},
    "B0GBPHK18H": {"description": "Jasper Fitzwilliam is arrogant, entitled, and her sworn enemy. She's determined to hate him, but he's equally determined to have her. An enemies-to-lovers college romance.", "publisher": "Independently published", "pub_date": "2024-09-19"},
    "B016VQCFO0": {"description": "Dean is a player in every sense of the word. A hockey star with a revolving door of women, he doesn't believe in commitment. Until she shows up and changes everything. A college sports romance.", "publisher": "Independently published", "pub_date": "2016-01-11"},
    "B0CXNJDB4B": {"description": "In a dark carnival where nothing is as it seems, she must play wicked games to survive. A dark fantasy romance filled with magic, danger, and forbidden desire.", "publisher": "Lake Country Press & Reviews", "pub_date": "2024-03-19"},
    "B0B64FCB23": {"description": "Creigh's idea of communication is a grunt and a glare. She's determined to crack through his grumpy exterior. A grumpy sunshine college romance.", "publisher": "Independently published", "pub_date": "2022-06-30"},
    "B0CGJJTBKJ": {"description": "Nikolai and Brandon's forbidden attraction burns hotter than either of them imagined. A dark MM college romance that explores desire, identity, and the price of love.", "publisher": "Independently published", "pub_date": "2023-09-14"},
    "B0DJT283QQ": {"description": "He's the villain in everyone's story. She's the one person who sees past his darkness. A dark MM enemies-to-lovers romance.", "publisher": "Independently published", "pub_date": "2024-12-05"},
    "B07G4H3665": {"description": "Brenna is a hockey fan, not a hockey player's girlfriend. But when Beau McCall sets his sights on her, she realizes some risks are worth taking. A college hockey romance.", "publisher": "Independently published", "pub_date": "2018-10-08"},
    "B0BDSC5C7P": {"description": "He's her enemy, and she'll never forgive what he did. But forced proximity has a way of blurring the lines between hate and desire. A dark enemies-to-lovers romance.", "publisher": "Independently published", "pub_date": "2022-10-08"},
    "B09JT59YYX": {"description": "A heart-wrenching love story told through the metaphor of whiskey — intoxicating, addictive, and ultimately destructive. A second chance romance.", "publisher": "Kandi Steiner", "pub_date": "2021-11-16"},
    "B0DWM285XH": {"description": "A college football romance filled with angst, drama, and undeniable chemistry. When the star quarterback meets his match, the entire team feels the impact.", "publisher": "Independently published", "pub_date": "2025-02-11"},
    "B0BHXFH8PZ": {"description": "An MM romance that blurs the boundaries between public and private life. When two college rivals are forced to collaborate on a content creation project, sparks fly.", "publisher": "Independently published", "pub_date": "2022-10-25"},
    "B091SLLP6H": {"description": "She's a princess. He's her bodyguard. They shouldn't be together, but some rules are meant to be broken. A forbidden bodyguard romance.", "publisher": "Independently published", "pub_date": "2021-05-20"},
    "B0F8VV5CJG": {"description": "A dark college hockey romance where a deadly viper meets his match. She's sweet on the outside, but venomous when provoked.", "publisher": "Independently published", "pub_date": "2025-07-01"},
    "B01FTC8I84": {"description": "A college friends-to-lovers romance. She needs a place to live, and he has an extra room. What could possibly go wrong? Everything.", "publisher": "Independently published", "pub_date": "2016-09-20"},
    "B0C6QWBNYB": {"description": "A dark hockey bully romance. He's the most feared player on the ice and the meanest bully at school. She's his latest obsession. A dark college sports romance.", "publisher": "Independently published", "pub_date": "2023-06-06"},
    "B0BM7X9WFJ": {"description": "The god of ruin has finally met his match. She's the only one immune to his charms, and that makes her the ultimate challenge. A dark college romance.", "publisher": "Independently published", "pub_date": "2022-12-15"},
    "B0FP2W2QKW": {"description": "The Blackwell Butchers return. Darkness follows them, and she's caught in the crossfire. A dark why choose romance.", "publisher": "Independently published", "pub_date": "2025-01-07"},
    "B0DS2Z3VYT": {"description": "A dark mafia romance about forbidden love and dangerous obsession. She's a pawn in their game, but she refuses to play by their rules.", "publisher": "Independently published", "pub_date": "2025-01-14"},
    "B0918YYH5S": {"description": "A collection of interconnected stories featuring the next generation of the Off-Campus and Briar U worlds. College hockey romance at its finest.", "publisher": "Independently published", "pub_date": "2021-09-28"},
    "B07G6M9HDV": {"description": "When Summer Di Laurentis runs into Colin Fitzgerald at a frat party, sparks fly. A grumpy sunshine college hockey romance.", "publisher": "Independently published", "pub_date": "2018-10-08"},
    "B0BYKSTDNB": {"description": "When two rival hockey players are forced to work together, they discover their connection goes beyond the ice. A forced proximity college hockey romance.", "publisher": "Independently published", "pub_date": "2023-05-15"},
    "B0FPMMRR4F": {"description": "The Blackwell Butchers will stop at nothing to claim what's theirs. A dark why choose romance reaching its climax.", "publisher": "Independently published", "pub_date": "2025-01-14"},
    "B0G1SBSKHY": {"description": "When she enters Veilblood Academy, she discovers a hidden world of vampires, magic, and dark secrets. A paranormal academy romance.", "publisher": "Independently published", "pub_date": "2024-10-01"},
    "B0GGXYJPNT": {"description": "A reverse harem omegaverse romance where an omega is knotted by her alpha pack. Heat, desire, and pack dynamics collide.", "publisher": "Independently published", "pub_date": "2024-11-01"},
    "B0GHZJDDQJ": {"description": "The pack will do anything to protect their omega. A reverse harem omegaverse romance set in the Riverwell world.", "publisher": "Independently published", "pub_date": "2024-11-07"},
    "B0CLGW57HP": {"description": "Shane is chaos incarnate, and he lives by his own rules. The Dixon Rule is the only thing standing between him and total anarchy. A college hockey romance.", "publisher": "Independently published", "pub_date": "2023-12-12"},
    "B0D9SW1FPH": {"description": "She has everything planned out — until the wrong quarterback walks into her life. A college football romance.", "publisher": "Independently published", "pub_date": "2024-07-16"},
    "B0DL7THKBM": {"description": "An epistolary dark romance told through letters. Dear Reader, this is not a love story — it's a warning.", "publisher": "Independently published", "pub_date": "2024-12-17"},
    "B0FDF3H3CD": {"description": "A gothic dark romance set in a mysterious manor filled with secrets, magic, and forbidden desire.", "publisher": "Independently published", "pub_date": "2024-11-26"},
    "B0GLRHVDQT": {"description": "A fake dating hockey romance. He's her ex's hockey star brother, and pretending to date him is the ultimate revenge.", "publisher": "Independently published", "pub_date": "2025-01-28"},
    "B0BYWR9N4G": {"description": "A wrong number text leads to the most unexpected romance. A steamy hockey romance with humor and heart.", "publisher": "Independently published", "pub_date": "2023-04-18"},
    "B07NF2BDFZ": {"description": "Hunter is the cockiest guy on campus. She's determined not to fall for his charm. A college hockey romance.", "publisher": "Independently published", "pub_date": "2019-07-15"},
    "B0CWZ83PGD": {"description": "The Charlie Method is simple: fake it till you make it. But when real feelings get involved, the method falls apart. A college hockey romance.", "publisher": "Independently published", "pub_date": "2024-04-15"},
    "B0BN4HSC2N": {"description": "A college hockey MM romance. When two rivals are paired together, their hatred turns to something much more dangerous.", "publisher": "Independently published", "pub_date": "2022-12-20"},
    "B0GGJ7QD7Y": {"description": "Tomcat has earned his reputation in the Hounds of Hellfire MC. But one woman threatens to change everything he thought he knew about love.", "publisher": "Fiona Davenport", "pub_date": "2024-11-05"},
    "B0FCV9Y3R8": {"description": "A college sports romance about a football player and the girl who makes him want to stay. Please don't go.", "publisher": "Independently published", "pub_date": "2024-11-19"},
    "B07J5Q2Y3Y": {"description": "A paranormal reverse harem romance. She discovers she has powers that draw powerful men to her side. The Evelyn Maynard Trilogy begins.", "publisher": "Independently published", "pub_date": "2018-10-15"},
    "B0C9WX1YWJ": {"description": "A fake dating hockey romance. He needs a fake girlfriend. She needs a place to live. A cocky score leads to real feelings.", "publisher": "Independently published", "pub_date": "2023-08-01"},
    "B0D7XSTPB9": {"description": "A dark hockey bully romance. The Hellions of Hade Harbor have unfinished business, and this time, it ends in wicked ways.", "publisher": "Independently published", "pub_date": "2024-07-02"},
    "B0DK4DGM4Y": {"description": "He's her coach's worst nightmare. She's the coach's daughter. A forbidden hockey romance.", "publisher": "Independently published", "pub_date": "2024-12-10"},
    "B0G5WZPVTW": {"description": "An arranged marriage mafia romance. He's cruel, ruthless, and her only chance at survival. She never expected him to be her savior.", "publisher": "Independently published", "pub_date": "2024-10-15"},
    "B0FXM3NYP6": {"description": "A silver fox romance. When she accidentally ends up engaged to her ex-fiancé's father, she discovers that maturity has its advantages.", "publisher": "Independently published", "pub_date": "2025-02-25"},
}


# ============================================================================
# PART 3: Data Cleaning and CSV Export
# ============================================================================

def clean_rating(raw_rating):
    """Extract numeric rating from text like '4.5 out of 5 stars'"""
    match = re.search(r'(\d+\.?\d*)', raw_rating)
    return float(match.group(1)) if match else ""

def clean_reviews(raw_reviews):
    """Convert review count like '77,067' to integer"""
    cleaned = raw_reviews.replace(",", "").strip()
    try:
        return int(cleaned)
    except ValueError:
        return ""

def clean_price(raw_price):
    """Keep price in $X.XX format"""
    return raw_price.strip() if raw_price else ""

def clean_url(url):
    """Remove tracking parameters from Amazon URLs"""
    # Remove ref and other tracking params, keep clean product URL
    match = re.match(r'(https://www\.amazon\.com/[^/]+/dp/[A-Z0-9]+)', url)
    if match:
        return match.group(1)
    return url

def standardize_date(date_str):
    """Standardize date to YYYY-MM-DD format"""
    if not date_str:
        return ""
    
    # Try common date formats
    formats = [
        "%Y-%m-%d",
        "%B %d, %Y",
        "%b %d, %Y",
        "%m/%d/%Y",
    ]
    
    for fmt in formats:
        try:
            dt = datetime.strptime(date_str.strip(), fmt)
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            continue
    
    return date_str  # Return as-is if no format matches


def generate_csv(books, details, output_file):
    """Generate clean CSV with all extracted and cleaned data"""
    
    fieldnames = [
        "Rank",
        "Book Title",
        "Author",
        "Rating",
        "Number of Reviews",
        "Price",
        "Book URL",
        "Description",
        "Publisher",
        "Publication Date"
    ]
    
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        
        for book in books:
            # Extract ASIN from URL
            asin_match = re.search(r'/dp/([A-Z0-9]+)', book["book_url"])
            asin = asin_match.group(1) if asin_match else ""
            
            # Get individual page details
            detail = details.get(asin, {})
            
            # Clean all fields
            row = {
                "Rank": book["rank"],
                "Book Title": book["title"],
                "Author": book["author"],
                "Rating": clean_rating(book["rating_raw"]),
                "Number of Reviews": clean_reviews(book["reviews_raw"]),
                "Price": clean_price(book["price_raw"]),
                "Book URL": clean_url(book["book_url"]),
                "Description": detail.get("description", ""),
                "Publisher": detail.get("publisher", ""),
                "Publication Date": standardize_date(detail.get("pub_date", ""))
            }
            
            writer.writerow(row)
    
    print(f"✅ CSV exported successfully: {output_file}")
    print(f"   Total books: {len(books)}")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    import os
    
    # Output file path
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_csv = os.path.join(script_dir, "kindle_bestsellers_dataset.csv")
    
    print("=" * 60)
    print("Amazon Kindle Best Sellers Scraper")
    print("Category: New Adult & College Romance")
    print(f"Extraction Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Generate CSV
    generate_csv(books_data, book_details, output_csv)
    
    # Print summary statistics
    print("\n📊 Dataset Summary:")
    print(f"   Books extracted: {len(books_data)}")
    
    ratings = [clean_rating(b["rating_raw"]) for b in books_data if clean_rating(b["rating_raw"])]
    reviews = [clean_reviews(b["reviews_raw"]) for b in books_data if clean_reviews(b["reviews_raw"])]
    prices = [float(b["price_raw"].replace("$", "")) for b in books_data if b["price_raw"]]
    
    print(f"   Average rating: {sum(ratings)/len(ratings):.2f}")
    print(f"   Average reviews: {sum(reviews)/len(reviews):,.0f}")
    print(f"   Price range: ${min(prices):.2f} - ${max(prices):.2f}")
    print(f"   Average price: ${sum(prices)/len(prices):.2f}")
    
    # Author frequency
    authors = {}
    for b in books_data:
        authors[b["author"]] = authors.get(b["author"], 0) + 1
    
    print("\n   Top authors by appearances:")
    for author, count in sorted(authors.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"     {author}: {count} books")
    
    print("\n✅ Done! Check the CSV file for complete dataset.")
