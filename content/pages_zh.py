"""Chinese pages. Source text is the live site's, with the corrections from the review."""
from pages import ADDRESS, DIRECTIONS

ZH_NAV = [("index", "首页"), ("about", "教会介绍"), ("meetings", "事奉例会"), ("location", "地点")]

ZH = [
    {
        "key": "index", "label": "首页",
        "title": "瑞珀教会 | 主日敬拜上午10点",
        "description": "欢迎参加瑞珀教会主日敬拜，每主日上午10点至12点。地址：" + ADDRESS + "。",
        "blocks": [
            {"t": "hero", "title": "瑞珀教会", "sub": "为着所有信徒，在这城市聚会的教会", "home": True,
             "actions": [("获取路线", DIRECTIONS, "primary")]},
            {"t": "facts", "items": [
                {"label": "星期日上午10点", "text": "主日敬拜上午10点至12点。详情请与宋新民（Simon Song）弟兄联系（<a href=\"mailto:shinmin.song@gmail.com\">shinmin.song@gmail.com</a>，(630) 294-5065）。"},
                {"label": "中英文联合敬拜", "text": "每月的第一个主日。"},
                {"label": "地点", "text": "8 S 130 Wehrli Road<br>Naperville, IL 60540"},
            ]},
            {"t": "prose", "h": "教会简介", "p": [
                "我们相信耶稣基督是神的儿子，是我们的救主。我们渴慕我们奇妙的救主，渴慕活在祂的同在里，生活配得祂的呼召。"
                "神的话告诉我们教会是基督的身体，是基督在各地的见证。瑞珀教会（Church in Naperville）是照着神的话由当地基督徒组成。"
                "教会有英语和中文敬拜。"],
             "cta": ("了解更多", "about.html")},
            {"t": "cards", "h": "事奉", "items": [
                {"h": "儿童服侍", "tag": "婴幼儿至五年级",
                 "p": "通过圣经中的人物和精心设计的游戏来认识神。", "href": "../children.html", "cta": "English page"},
                {"h": "青少年服侍", "tag": "6至12年级",
                 "p": "和爱主的年轻人一起敬拜神并扎根在神的话里。", "href": "../youth.html", "cta": "English page"},
                {"h": "查经小组", "tag": "成人和家庭",
                 "p": "在各家中和其他信徒一起学习和应用神的话。", "href": "../meetings.html#small-groups", "cta": "English page"},
            ]},
            {"t": "verse", "h": "主耶稣为着所有信徒的祷告",
             "text": "使他们都合而为一，像父你在我里面，我在你里面一样；使他们也在我们里面，让世人相信你差了我来。",
             "ref": "约翰福音 17:21"},
        ],
        "notes": [
            "Chinese readers get their own menu, so the English menu and its 15 loose buttons are not needed here.",
            "The slideshow that changed by itself is replaced by plain text and a button.",
            "The heading \"Location\" is now Chinese (地点), the verse is written 约翰福音 17:21, and the address matches the English pages.",
            "The three cards that had no link now have one. For now they open the English pages, because the Chinese ones do not exist yet.",
        ],
    },
    {
        "key": "about", "label": "教会介绍",
        "title": "教会介绍 | 瑞珀教会",
        "description": "我们是谁，我们相信什么，以及怎样加入瑞珀教会。",
        "blocks": [
            {"t": "hero", "title": "教会介绍",
             "verse": {"text": "他也是教会全体之首。他是元始，是从死里首先复生的，使他可以在凡事上居首位。", "ref": "歌罗西书 1:18"}},
            {"t": "prose", "h": "我们是谁？", "p": [
                "我们是耶稣基督的信徒。因信来到一起敬拜祂，学习祂的话语，祷告，传福音，并事奉祂。"
                "目的是为着建造祂的教会，就是基督的身体，祂在地上的见证。"
                "除了耶稣基督以外我们没有其他的名称和教派。我们以神的话为唯一的真理。",
                "在我们的聚会中，所有的弟兄姊妹都是参与者。我们一起享受，唱诗，祷告，分享。"
                "主日我们享用主的饼和杯，然后是教会中老练的弟兄们传讲主的话。"
                "我们每周有祷告聚会，查经小组，和青少年聚会。主日有儿童服侍。"
                "我们也参与中西部地区教会的特会和训练。",
                "瑞珀教会成立于1994年。瑞珀教会的名字是根据圣经里教会是以所在的城市为单位的原则。"
                "1995年我们买下位于瑞珀市 24 W 175 Hobson Road 的一会所。"
                "因扩展的需要，2001年我们买下位于 8 S 130 Wehrli Road 的二会所。"
                "此后，我们在 8 S 130 Wehrli Road 建成了更大的新会所，以满足不同语言，儿童，青少年聚会，和其它教会活动的需要。"
                "新会所已经正式启用，现在教会的聚会都在这一个会所举行。"]},
            {"t": "confirm", "text": "新会所是否已经正式启用？启用日期是哪一天？(Has the grand opening been held, and on what date?)"},
            {"t": "prose", "h": "我怎样加入？", "p": [
                "按照圣经的教导，进入基督身体的交通，就是加入教会的唯一途径是相信耶稣基督受洗而在主神圣的生命里重生。",
                "也就是说，所有这地信主的已经属于当地的教会。如果你已经接受耶稣基督为你的救主，你已是教会的成员。"],
             "cta": ("来一起聚会", "location.html")},
        ],
        "notes": [
            "Corrections to the Chinese text: 城示 is now 城市, 目地 is 目的, 阔展 is 扩展, and 哥罗西 is 歌罗西书.",
            "The word 事奉 is used everywhere (the old site mixed it with 侍奉). Please check that this is the word the church prefers.",
            "Sentences end with the Chinese full stop, and the heading 我怎样加入？ is above its own answer, also on phones.",
            "The history now ends with the new hall, and 姊妹聚会 is no longer in the list of weekly meetings.",
        ],
    },
    {
        "key": "meetings", "label": "事奉例会",
        "title": "事奉例会 | 瑞珀教会",
        "description": "主日敬拜、教会祷告和青少年聚会的时间与联系方式。",
        "blocks": [
            {"t": "hero", "title": "来敬拜我们的王",
             "verse": {"text": "普天下当向耶和华欢呼！你们当乐意事奉耶和华，当来向他歌唱。", "ref": "诗篇 100:1-2"}},
            {"t": "prose", "h": "主日敬拜", "p": [
                "我们的主日敬拜的时间是上午十点。英语敬拜和中文敬拜都在同一个会所。"
                "弟兄姊妹一起唱诗祷告赞美神，享用主的饼和杯。然后是主日信息，由教会中弟兄们传讲主的话。"
                "主日有儿童服侍。结束后有午餐。"]},
            {"t": "prose", "h": "教会祷告", "p": [
                "每周二为教会祷告。每月第一周的祷告为中英语联合祷告。每月第三周祷告为中文祷告。"
                "周二晚8点在教会或线上（Zoom）。其他的祷告在各组。详情请与高振腾弟兄（Louis Gau，<a href=\"mailto:louisgau@gmail.com\">louisgau@gmail.com</a>，(630) 946-9998）联系。"]},
            {"t": "prose", "h": "青少年聚会", "p": [
                "青少年聚会帮助青年人学习神的话，把爱神的青年人联系在一起。"
                "要“逃避少年的私欲”，青年人就要“同那清心祷告主的人追求公义、信德、仁爱、和平”（提摩太后书 2:22）。详情请与 Peter Dong（<a href=\"mailto:lesphys@gmail.com\">lesphys@gmail.com</a>）联系。"]},
        ],
        "notes": [
            "The three headings follow the order of the page: 主日敬拜, 教会祷告, 青少年聚会. The 姊妹聚会 section was removed.",
            "Both languages now meet in one hall, so the two hall numbers are gone.",
            "Punctuation is fixed: （Zoom） has matching brackets, the time is 周二晚8点, and the verse uses “ ” quotation marks.",
            "Contacts are exactly as on the old page.",
        ],
    },
    {
        "key": "location", "label": "地点",
        "title": "地点 | 瑞珀教会",
        "description": "瑞珀教会的地址和地图：" + ADDRESS + "。",
        "blocks": [
            {"t": "hero", "title": "教会地点", "actions": [("获取路线", DIRECTIONS, "primary")]},
            {"t": "address", "zh": True},
            {"t": "map"},
        ],
        "notes": [
            "The address sits on a plain background above the map (on the old page it lay on a photo and was hard to read).",
            "The big empty space at the bottom is gone, and the Get directions button is new.",
        ],
    },
]
