"""Shared content for both staging designs.

One source of text, two looks: build.py renders these blocks with the
templates in templates/a and templates/b, so reviewers compare design,
not wording. Personal names, emails and phone numbers are never stored
here (tests/check.py enforces it).
"""

ADDRESS = "8 S 130 Wehrli Road, Naperville, IL 60540"
MAPS_Q = "8+S+130+Wehrli+Road,+Naperville,+IL+60540"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&destination=" + MAPS_Q
MAP_EMBED = "https://www.google.com/maps?q=" + MAPS_Q + "&output=embed"

REV = {
    "text": "And the Spirit and the bride say, “Come.” And let him who hears say, “Come.” "
            "And let him who is thirsty come; let him who wills take the water of life freely.",
    "ref": "Revelation 22:17",
}

# ---------------------------------------------------------------- English
EN_NAV = [
    ("index", "Home"), ("about", "About"), ("meetings", "Meetings"),
    ("children", "Children"), ("youth", "Youth"), ("events", "Events"),
    ("get-connected", "Get Connected"), ("prayer-request", "Prayer Request"),
    ("location", "Location"),
]

EN = [
    {
        "key": "index", "label": "Home",
        "title": "The Church in Naperville | Sunday Worship at 10 AM",
        "description": "Join us for worship on Sundays from 10 AM to noon at " + ADDRESS +
                       ". English and Chinese meetings. All believers are welcome.",
        "blocks": [
            {"t": "hero", "kicker": "Welcome", "title": "Meeting as the church in the city for all the believers",
             "verse": REV, "home": True,
             "actions": [("Get directions", DIRECTIONS, "primary"), ("Contact us", "get-connected.html", "secondary")]},
            {"t": "facts", "items": [
                {"label": "Sundays at 10 AM", "text": "Sunday worship is from 10 AM to noon. Please contact Ben Samulak (<a href=\"mailto:ben.samulak@yahoo.com\">ben.samulak@yahoo.com</a>) for details."},
                {"label": "Corporate worship", "text": "On the first Sunday of each month, both language groups meet together."},
                {"label": "Where", "text": "8 S 130 Wehrli Road<br>Naperville, IL 60540"},
            ]},
            {"t": "confirm", "text": "Which hall do the English and the Chinese meetings use now? The old pages disagree (Hall 1, Hall 2, or both)."},
            {"t": "prose", "h": "About the church", "p": [
                "We are believers in Jesus Christ, the Son of God, who hold to the common Christian faith. "
                "We desire to know our wonderful Lord, to live in His presence, and to walk worthily of His calling.",
                "God’s word shows us that Christ has one body, which is practically testified of as churches in cities on the earth. "
                "Hence we meet as the church in Naperville, which includes all genuine believers in Christ in this city. "
                "Practically, we currently hold church meetings in English and Mandarin Chinese."],
             "cta": ("More about us", "about.html")},
            {"t": "cards", "h": "Ministries", "items": [
                {"h": "Children’s Ministry", "tag": "Grades K-5",
                 "p": "Learn about God through Bible-based character lessons and structured play.", "href": "children.html"},
                {"h": "Youth Ministry", "tag": "Grades 6-12",
                 "p": "Get connected with young lovers of Jesus while worshipping Him and getting grounded in His Word.", "href": "youth.html"},
                {"h": "Small Groups", "tag": "Adults and families",
                 "p": "Study and apply God’s Word with other believers in the home setting.", "href": "meetings.html#small-groups"},
            ]},
            {"t": "confirm", "text": "The children’s age range: the home page says Grades K-5, the Children’s Service page says Pre-K to 5th grade. Which is right?"},
            {"t": "verse", "h": "Jesus’ prayer for all the believers",
             "text": "“That they all may be one; even as You, Father, are in Me and I in You, that they also may be in Us; "
                     "that the world may believe that You have sent Me.”", "ref": "John 17:21"},
        ],
        "notes": [
            "The time and the address sit right under the top banner, also on phones (on the old site they are hidden on phones).",
            "The Revelation verse moved here from the header of every page.",
            "“Sundays @ 10 AM” is now “Sundays at 10 AM”, and the address is written one way: 8 S 130 Wehrli Road, Naperville, IL 60540.",
            "The three ministry cards have the same size, the same text position and a link each (the old Children’s card had none).",
            "The contact details in the footer and on the pages are the same as on the current site. The review asks the church whether four personal numbers should stay on every page.",
        ],
    },
    {
        "key": "about", "label": "About",
        "title": "About Us | The Church in Naperville",
        "description": "Who we are, what we believe and how to join. We are believers in Jesus Christ who have met as the church in Naperville since 1994.",
        "blocks": [
            {"t": "hero", "title": "About the church",
             "verse": {"text": "And He is the Head of the Body, the church; He is the beginning, the Firstborn from the dead, that He Himself might have the first place in all things.", "ref": "Colossians 1:18"}},
            {"t": "prose", "h": "Who are we?", "p": [
                "We are believers in Jesus Christ who simply come together to worship Him, study His word, pray, preach the gospel, and serve Him "
                "for the building up of the Church, the Body of Christ, as His testimony on the earth. We take no name other than the name of Jesus Christ "
                "and thus have no denomination. We hold to the Word of God as our unique standard of truth.",
                "All brothers and sisters are active participants of the enjoyment of Christ and freely sing, pray and share in our meetings. "
                "On Lord’s Day, we enjoy the Lord’s Table and a message on God’s Word shared by experienced brothers among us. "
                "We hold weekly prayer meetings, sisters’ meetings, adult home meetings and youth meetings. Children’s service is provided on Lord’s Day. "
                "We attend joint church conferences and trainings together with other churches in the Midwest area.",
                "We began meeting as the Church in Naperville in 1994. We used this name because in the Bible, churches are distinguished by city alone. "
                "We purchased our first meeting place, Hall 1, on 24 W 175 Hobson Road in 1995. By 2001, we had expanded and purchased our Hall 2 on "
                "8 S 130 Wehrli Road, Naperville. We plan to build a larger meeting facility next to Hall 2 to accommodate the growing needs of multiple "
                "language meetings, children’s meetings, youth meetings, and various activities in the church life."]},
            {"t": "confirm", "text": "The Events page speaks of “our new meeting hall”, but this page still says a larger facility is only planned. Which wording is current?"},
            {"t": "prose", "h": "How do I join this church?", "p": [
                "In the New Testament, the only way to enter into the genuine fellowship of the Body of Christ, and thus to join the New Testament church, "
                "is by believing in Jesus Christ and being born again with His divine life to become a member of the Body of Christ.",
                "This means that in reality, all of the believers in Christ living in our locality are already in the local church here; there is no need for you "
                "to “join”. You already did when you believed in Jesus Christ as your Savior."],
             "cta": ("Come and visit", "location.html")},
        ],
        "notes": [
            "The page title is at the top, where it belongs (on phones it used to be after all the text).",
            "Headings and paragraphs start at the same left edge, and the verse has room above and below it.",
            "The hall address is written the same way as everywhere else on the site.",
        ],
    },
    {
        "key": "meetings", "label": "Meetings",
        "title": "Meetings | The Church in Naperville",
        "description": "Sunday worship at 10 AM, prayer meeting, sisters’ meeting and youth meeting. See how each meeting works and whom to contact.",
        "blocks": [
            {"t": "hero", "title": "Come worship the King!",
             "verse": {"text": "Make a joyful noise to Jehovah, all the earth. Serve Jehovah with rejoicing; Come before His presence with joyful singing.", "ref": "Psalms 100:1-2"}},
            {"t": "prose", "h": "Lord’s Day worship", "id": "worship", "p": [
                "Worship begins at 10 AM with the Lord’s Table meeting. All participants are free to sing and offer praises and prayer in worship to our Lord, "
                "as well as partake in communion. After singing, we enjoy a message on the living Word of God and its application to daily life."]},
            {"t": "confirm", "text": "Where do the English and the Chinese meetings take place now?"},
            {"t": "prose", "h": "Prayer meeting", "id": "prayer", "p": [
                "Our church prayer meetings are held each Tuesday. The prayer meeting for the first week of the month is our corporate prayer meeting, "
                "with English and Chinese speaking coming together to pray. The third week’s prayer meeting is church-wide Chinese. "
                "All prayer meetings are currently held on Zoom. Please contact Louis Gau for details."]},
            {"t": "confirm", "text": "What time does the Tuesday prayer meeting start, and can people come in person? (The Chinese page says 8 PM, at church or on Zoom.)"},
            {"t": "prose", "h": "Sisters’ meeting", "id": "sisters", "p": [
                "The sisters’ meeting via Zoom gives our sisters the opportunity to study God’s Word and special topics of interest while connecting "
                "through sharing life experiences. Non-believers are welcome to attend. Please contact May Gau (<a href=\"mailto:jtgau@yahoo.com\">jtgau@yahoo.com</a>) for details."]},
            {"t": "confirm", "text": "On which day and at what time do the English-speaking sisters meet? (The Chinese page says Thursday at 2 PM.)"},
            {"t": "prose", "h": "Youth meeting", "id": "youth", "p": [
                "The burden of the youth program is to help young ones know God’s Word and connect with others who have a heart for Jesus. "
                "The only way to “flee youthful lusts” from this world is to “pursue righteousness, faith, love, peace with those who call on the Lord "
                "out of a pure heart” (2 Timothy 2:22). Please contact Peter Dong (<a href=\"mailto:lesphys@gmail.com\">lesphys@gmail.com</a>) for details on youth gatherings."],
             "cta": ("More about youth meetings", "youth.html")},
            {"t": "prose", "h": "Small groups", "id": "small-groups", "p": [
                "Study and apply God’s Word with other believers in the home setting. Adults and families are welcome."]},
            {"t": "confirm", "text": "When and where do small groups meet, and whom should a visitor contact? The old site never says."},
        ],
        "notes": [
            "The title and the Psalm verse show fully (a white block covered them on the old page).",
            "A Small Groups section was added, because the home page links to it and the old Meetings page said nothing about it.",
            "“Learn More” now says “More about youth meetings”.",
            "Contacts are exactly as on the old page, written as plain sentences.",
        ],
    },
    {
        "key": "children", "label": "Children",
        "title": "Children’s Service | The Church in Naperville",
        "description": "Bible-based lessons and play for children during Sunday worship at the church in Naperville.",
        "blocks": [
            {"t": "hero", "title": "Children’s Service",
             "verse": {"text": "Train up a child in the way he should go; even when he is old he will not depart from it.", "ref": "Proverbs 22:6"}},
            {"t": "prose", "p": ["During each worship service our children will have time to deepen their relationship with Christ. They learn about God through Bible-based character lessons and structured play."]},
            {"t": "cards", "h": "Classes", "items": [
                {"h": "Pre-K", "tag": "Sunday worship"},
                {"h": "1st-2nd grade", "tag": "Sunday worship"},
                {"h": "3rd-5th grade", "tag": "Sunday worship"},
            ]},
            {"t": "confirm", "text": "What is the youngest age the Children’s Service takes?"},
            {"t": "confirm", "text": "Photos of children: have the parents agreed in writing? Until then, this preview shows no photos."},
            {"t": "cta", "text": "Bringing children for the first time?", "actions": [("Contact us", "get-connected.html", "primary")]},
        ],
        "notes": [
            "Three columns, each with one heading: Pre-K, 1st-2nd grade, 3rd-5th grade (stray spaces around the hyphens are gone).",
            "This page is now in the menu as Children. On the old site, the menu item opened the Meetings page by mistake.",
            "The video that started by itself is not included. Visitors should start videos themselves.",
        ],
    },
    {
        "key": "youth", "label": "Youth",
        "title": "Youth | The Church in Naperville",
        "description": "Meetings and events for junior high and high school students, grades 6 to 12.",
        "blocks": [
            {"t": "hero", "title": "Junior high and high school events",
             "verse": {"text": "Let no one despise your youth, but be a pattern to the believers in word, in conduct, in love, in faith, in purity.", "ref": "1 Timothy 4:12"}},
            {"t": "prose", "h": "Upcoming events", "p": ["Please contact Peter Dong (<a href=\"mailto:lesphys@gmail.com\">lesphys@gmail.com</a>) with any youth-related questions."]},
            {"t": "confirm", "text": "What is the next youth event? The old page lists none, only the contact."},
            {"t": "prose", "h": "About youth meetings", "p": [
                "The burden of the youth program is to help young ones know God’s Word and connect with others who have a heart for Jesus. "
                "The only way to “flee youthful lusts” from this world is to “pursue righteousness, faith, love, peace with those who call on the Lord "
                "out of a pure heart” (2 Timothy 2:22)."],
             "cta": ("Ask about youth gatherings", "get-connected.html")},
        ],
        "notes": [
            "The verse reference is corrected: 1 Timothy 4:12 (the old page said 2 Timothy 4:12).",
            "The title and verse sit on a plain background (the old page had a confetti pattern).",
            "The two big empty areas at the bottom are gone.",
        ],
    },
    {
        "key": "events", "label": "Events",
        "title": "Events | The Church in Naperville",
        "description": "Upcoming conferences, picnics and gatherings, with photos from past events.",
        "blocks": [
            {"t": "hero", "title": "Events"},
            {"t": "prose", "h": "Upcoming events", "p": [
                "No special events right now. Join us any Sunday at 10 AM."],
             "cta": ("Get directions", DIRECTIONS)},
            {"t": "confirm", "text": "Is there a next event to announce? When there is, it goes here with a clear “Register” link."},
            {"t": "past", "h": "Past events", "items": [
                {"h": "February 2026 English Conference in Naperville", "date": "February 14-15, 2026",
                 "p": "Dear saints, we were delighted to invite you to a regional conference on February 14-15, 2026 in Naperville, Illinois, "
                      "in our new meeting hall. We had three meetings together and time for sharing and fellowship. The church was pleased to provide lodging "
                      "for those who requested it as well as children’s service for all ages during the meetings, dinner on Saturday and lunch on the Lord’s Day. "
                      "Translation into Chinese was also provided. The topic of the conference was “Christ, the Church, and Building in 1 Corinthians”. "
                      "Rex Beck and a brother from Cleveland were the conference speakers. "
                      "Schedule: February 14, 3:00 to 5:00 p.m. Meeting 1, 5:00 to 6:30 p.m. dinner, 6:30 to 8:30 p.m. Meeting 2. "
                      "February 15, 9:30 a.m. to 12:00 p.m. Lord’s table and Meeting 3. Location: 8 S 130 Wehrli Road, Naperville, IL 60540. "
                      "Your brothers from the church in Naperville, Peter Dong, Ben Samulak, Simon Song."},
                {"h": "Church picnic", "date": "June 2, 2024", "p": "Singing our praises to God.", "photos": True},
                {"h": "Church picnic", "date": "August 27, 2023", "p": "", "photos": True},
                {"h": "Church picnic", "date": "June 25, 2023", "p": "", "photos": True},
            ]},
            {"t": "backtop"},
        ],
        "notes": [
            "The ended February 2026 conference moved under Past events, and the dead “register by clicking here” line is gone.",
            "The page starts with Upcoming events. When nothing is planned, it says so and invites people to Sunday worship.",
            "The three picnic headings use one style, with the date on the same line as the name.",
            "A “Back to top” link closes the page. The old page was about ten screens long.",
            "Photo spaces are empty on purpose: pictures with children need parents’ permission first.",
        ],
    },
    {
        "key": "get-connected", "label": "Get Connected",
        "title": "Get Connected | The Church in Naperville",
        "description": "New here, or do you have a question? Send us a message and someone from the church will reply.",
        "blocks": [
            {"t": "hero", "title": "Get connected", "sub": "New here, or do you have a question? Send us a message and someone from the church will reply."},
            {"t": "form", "id": "connect"},
            {"t": "confirm", "text": "Who should receive these messages? Nothing is sent from this preview."},
        ],
        "notes": [
            "The form has a box for the message (the old one had none), marks required boxes with a star, and checks the email.",
            "The form is centered with equal margins on both sides.",
            "This is a demo. Nothing you type is sent or stored.",
        ],
    },
    {
        "key": "prayer-request", "label": "Prayer Request",
        "title": "Prayer Request | The Church in Naperville",
        "description": "Tell us how we can pray for you. You can ask for a reply or simply share your request.",
        "blocks": [
            {"t": "hero", "title": "How can we pray for you?",
             "verse": {"text": "In nothing be anxious, but in everything, by prayer and petition with thanksgiving, let your requests be made known to God.", "ref": "Philippians 4:6"}},
            {"t": "form", "id": "prayer"},
            {"t": "verse", "text": "And if we know that he hears us, whatever we ask, we know that we have what we asked of him.", "ref": "1 John 5:15"},
            {"t": "confirm", "text": "Who reads the prayer requests? One sentence under the button will say so."},
        ],
        "notes": [
            "One big box for the request, put first, instead of three one-line boxes.",
            "Name and email are optional, and the email is needed only if you want a reply.",
            "Both verses are centered, without the shadow effect, and the dashes in 1 John 5:15 are fixed.",
            "This is a demo. Nothing you type is sent or stored.",
        ],
    },
    {
        "key": "location", "label": "Location",
        "title": "Location and Directions | The Church in Naperville",
        "description": ADDRESS + ". Map and directions to Sunday worship at 10 AM.",
        "blocks": [
            {"t": "hero", "title": "Meeting location",
             "sub": "English-speaking and Chinese-speaking meetings, church-wide lunches, and monthly corporate meetings.",
             "actions": [("Get directions", DIRECTIONS, "primary")]},
            {"t": "address"},
            {"t": "map"},
            {"t": "confirm", "text": "Which hall is used for which meeting? This page shows one address for everyone."},
        ],
        "notes": [
            "The address is written in normal size above the map, with a Get directions button.",
            "The ZIP code is 60540 everywhere (the old map link used 60565).",
            "The big empty space under the map is gone.",
            "The map label says the church name and the address.",
        ],
    },
]

