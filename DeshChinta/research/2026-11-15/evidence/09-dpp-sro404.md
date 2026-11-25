# 09-dpp-sro404

Source: https://www.dpp.gov.bd/bgpress/index.php/document/get_extraordinary/63429

Department of Printing and Publications - Bangladesh Government Press
function submitform()
                        {
                            document.getElementById("frmsearch").submit();
                        }
#testdiv {width:600px; margin:0px auto; border:1px solid #ccc; padding:20px 25px 12px; background:#fff}
                        .tbox {position:absolute; display:none; padding:14px 17px; z-index:900}
                        .tinner {padding:15px; -moz-border-radius:5px; border-radius:5px; background:#fff url(images/preload.gif) no-repeat 50% 50%; border-right:1px solid #333; border-bottom:1px solid #333}
                        .tmask {position:absolute; display:none; top:0px; left:0px; height:100%; width:100%; background:#000; z-index:800}
                        .tclose {position:absolute; top:0px; right:0px; width:30px; height:30px; cursor:pointer; background:url(../../../images/close.png) no-repeat}
                        .tclose:hover {background-position:0 -30px}

                        #error {background:#ff6969; color:#fff; text-shadow:1px 1px #cf5454; border-right:1px solid #000; border-bottom:1px solid #000; padding:0}
                        #error .tcontent {padding:10px 14px 11px; border:1px solid #ffb8b8; -moz-border-radius:5px; border-radius:5px}
                        #success {font-size:16px; background:#2ea125; text-shadow:1px 1px #1b6116; border-right:1px solid #000; border-bottom:1px solid #000; padding:10; -moz-border-radius:0; border-radius:0; color:#FF0;}
                        #bluemask {background:#4195aa}
                        #frameless {padding:0}
                        #frameless .tclose {left:6px}
.mojib_countdown{
            display: flex;
			flex-flow: row wrap;
			width:630px
        }
        .mojib_countdown > a > img {
            height: 100px;
			margin-top:20px;
            margin: 0px 0px 0px 0px;
        }
        .flip-clock {
            text-align: center;
            -webkit-perspective: 400px;
            perspective: 400px;
            margin: 60px 20px 0px 50px;
            float: left;
        }

        .flip-clock *,
        .flip-clock *:before,
        .flip-clock *:after {
            box-sizing: border-box;
        }

        .flip-clock__piece {
            display: inline-block;
            margin: 0 5px;
        }

        .flip-clock__slot {
            font-size: 1.5vw;
            display: block;
            margin-top: 10px;
            color: #3e006d;
            font-weight: bold;
        }

        .card {
            display: block;
            position: relative;
            padding-bottom: 0.72em;
            font-size: 3vw;
            line-height: 0.95;
        }

        .card__top,
        .card__bottom,
        .card__back::before,
        .card__back::after {
            display: block;
            height: 0.72em;
            color: #ec1e25;
            background: #70de2d;
            padding: 0.25em 0.25em;
            border-radius: 0.15em 0.15em 0 0;
            backface-visiblity: hidden;
            -webkit-transform-style: preserve-3d;
            transform-style: preserve-3d;
            width: 1.8em;
            -webkit-transform: translateZ(0);
            transform: translateZ(0);
        }

        .card__bottom {
            color: #ec1e25;
            position: absolute;
            top: 50%;
            left: 0;
            border-top: solid 1px #70de2d;
            background: #70de2d;
            border-radius: 0 0 0.15em 0.15em;
            pointer-events: none;
            overflow: hidden;
        }

        .card__bottom::after {
            display: block;
            margin-top: -0.72em;
        }

        .card__back::before,
        .card__bottom::after {
            content: attr(data-value);
        }

        .card__back {
            position: absolute;
            top: 0;
            height: 100%;
            left: 0%;
            pointer-events: none;
        }

        .card__back::before {
            position: relative;
            z-index: -1;
            overflow: hidden;
        }

        .flip .card__back::before {
            -webkit-animation: flipTop 0.3s cubic-bezier(0.37, 0.01, 0.94, 0.35);
            animation: flipTop 0.3s cubic-bezier(0.37, 0.01, 0.94, 0.35);
            -webkit-animation-fill-mode: both;
            animation-fill-mode: both;
            -webkit-transform-origin: center bottom;
            transform-origin: center bottom;
        }

        .flip .card__back .card__bottom {
            -webkit-transform-origin: center top;
            transform-origin: center top;
            -webkit-animation-fill-mode: both;
            animation-fill-mode: both;
            -webkit-animation: flipBottom 0.6s cubic-bezier(0.15, 0.45, 0.28, 1);
            animation: flipBottom 0.6s cubic-bezier(0.15, 0.45, 0.28, 1);
        }

        @-webkit-keyframes flipTop {
            0% {
                -webkit-transform: rotateX(0deg);
                transform: rotateX(0deg);
                z-index: 2;
            }
            0%,
            99% {
                opacity: 0.99;
            }
            100% {
                -webkit-transform: rotateX(-90deg);
                transform: rotateX(-90deg);
                opacity: 0;
            }
        }

        @keyframes flipTop {
            0% {
                -webkit-transform: rotateX(0deg);
                transform: rotateX(0deg);
                z-index: 2;
            }
            0%,
            99% {
                opacity: 0.99;
            }
            100% {
                -webkit-transform: rotateX(-90deg);
                transform: rotateX(-90deg);
                opacity: 0;
            }
        }

        @-webkit-keyframes flipBottom {
            0%,
            50% {
                z-index: -1;
                -webkit-transform: rotateX(90deg);
                transform: rotateX(90deg);
                opacity: 0;
            }
            51% {
                opacity: 0.99;
            }
            100% {
                opacity: 0.99;
                -webkit-transform: rotateX(0deg);
                transform: rotateX(0deg);
                z-index: 5;
            }
        }

        @keyframes flipBottom {
            0%,
            50% {
                z-index: -1;
                -webkit-transform: rotateX(90deg);
                transform: rotateX(90deg);
                opacity: 0;
            }
            51% {
                opacity: 0.99;
            }
            100% {
                opacity: 0.99;
                -webkit-transform: rotateX(0deg);
                transform: rotateX(0deg);
                z-index: 5;
            }
        }

        button, input, optgroup, select, textarea {
            font-size: 11px !important;
            line-height: normal !important;
        }

        .mojib_countdown > img {
            height: 160px;
            margin: 0px 0px 0px 0px;
        }

        .mojib_countdown > a > img {
            height: 160px;
            margin: 0px 0px 0px 0px;
        }

        @media (max-width: 480px) {
            #countdown_block {
                width: 100%;
            }

            .mojib_countdown {
                margin-bottom: 10px;
            }

            .mojib_countdown > img {
                height: 140px;
            }

            .mojib_countdown > a > img {
                height: 140px;
            }

            .card {
                font-size: 10vw;
            }

            .flip-clock__slot {
                font-size: 6vw;
                margin: 10px 0 15px 0;
            }

            .flip-clock {
                position: relative;
                left: 15px;
                margin: 0px 0px 0px 0px;
            }
        }

        @media (min-width: 1920px) {
            .flip-clock {
                position: relative;
                left: 15px;
                margin: 0px 0px 0px 0px;
            }

            .card {
                font-size: 2vw;
            }

            .flip-clock__slot {
                font-size: 1vw;
            }
        }
Government of the People's Republic of Bangladesh
HOME
|
LINK
|
CONTACT US
|
SITEMAP
|
FAQ
|
SEARCH
About Us
Activities
Focus & Objectives
Service
Key Personnel
Organogram
inventory
Tenders
Survey
Government Gazettes
Weekly Gazette
Extraordinary Gazette
Notice
Statistics
Photo Gallery
Media
Audio
Video
Feedback
News
Citizen Charter
Events
Bangladesh Government Press
Government Printing Press
Bangladesh Security Printing Press
Bangladesh Forms and Publications Office
Bangladesh Stationery Office
Dhaka
Chattogram
Khulna
Bogura
Barishal
Rangpur
Sylhet
Mymensingh
Home   »
Extraordinary Gazette
Extraordinary Gazette  »
Extraordinary Gazette of November 2026
Date
Title
Ministry
Page
11-Nov-2026
এস, আর, ও নং ৪০৪-আইন/২০২৬।--ইউনিয়ন পরিষদ (নির্বাচন আচরণ) বিধিমালা, ২০২৬ এর সংশোধন।
Election Commission Secretariat
26959
A Handbook of Government Press
Citizen Charter of Bangladesh Government Press
Government Calendar 2026
APA 2024-25
view all
President's Office
Prime Minister’s Office
Cabinet Division
Ministry of Public Administration
Bangladesh Govt. Website
Online Requisition
Online Forms
Online Letter Process
Inventory Management
Online Survey
Online Gazette Archive
Web Mail
E-mail :
Terms of Use
|
Privacy Policy
Copyright © 2018 Bangladesh Government Press. Developed & Maintained by
Business Automation Ltd.
Updated by Global Technolgoy Advancement
(function (i, s, o, g, r, a, m) {
                                                                    i['GoogleAnalyticsObject'] = r;
                                                                    i[r] = i[r] || function () {
                                                                        (i[r].q = i[r].q || []).push(arguments)
                                                                    }, i[r].l = 1 * new Date();
                                                                    a = s.createElement(o),
                                                                            m = s.getElementsByTagName(o)[0];
                                                                    a.async = 1;
                                                                    a.src = g;
                                                                    m.parentNode.insertBefore(a, m)
                                                                })(window, document, 'script', '//www.google-analytics.com/analytics.js', 'ga');

                                                                ga('create', 'UA-46564576-1', 'dpp.gov.bd');
                                                                ga('send', 'pageview');
var cur_lang = 'bn';

    function CountdownTracker(label, value) {
        var el = document.createElement('span');
        el.className = 'flip-clock__piece';
        el.innerHTML = '<b class="flip-clock__card card"><b class="card__top"></b><b class="card__bottom"></b><b class="card__back"><b class="card__bottom"></b></b></b>' +
            '<span class="flip-clock__slot">' + label + '</span>';
        this.el = el;
        var top = el.querySelector('.card__top'),
            bottom = el.querySelector('.card__bottom'),
            back = el.querySelector('.card__back'),
            backBottom = el.querySelector('.card__back .card__bottom');
        this.update = function (val) {
            val = ('0' + val).slice(-2);
            if (val !== this.currentValue) {
                if (this.currentValue >= 0) {
                    back.setAttribute('data-value', this.currentValue);
                    bottom.setAttribute('data-value', this.currentValue);
                }
                this.currentValue = val;
                top.innerText = this.currentValue;
                backBottom.setAttribute('data-value', this.currentValue);
                this.el.classList.remove('flip');
                void this.el.offsetWidth;
                this.el.classList.add('flip');
            }
        };
        this.update(value);
    }

    function convert_bangla(number) {
        var array=number.toString().split("");
        var result="";
        var output=[];
        output['1']='১';
        output['2']='২';
        output['3']='৩';
        output['4']='৪';
        output['5']='৫';
        output['6']='৬';
        output['7']='৭';
        output['8']='৮';
        output['9']='৯';
        output['0']='০';
        var values=['1','2','3','4','5','6','7','8','9','0'];
        for (var i=0 ;i<array.length;i++){
            result+=output[array[i]+""];
        }
        return result;
    }

    function getTimeRemaining(endtime) {
        var t = Date.parse(endtime) - Date.parse(new Date());
        if (cur_lang == 'bn') {
            return {
                'Total': t,
                'দিন': Math.floor(t / (1000 * 60 * 60 * 24)),
                'ঘণ্টা': Math.floor((t / (1000 * 60 * 60)) % 24),
                'মিনিট': Math.floor((t / 1000 / 60) % 60),
                'সেকেন্ড': Math.floor((t / 1000) % 60)
            };
        } else if (cur_lang == 'en') {
            return {
                'Total': t,
                'Days': Math.floor(t / (1000 * 60 * 60 * 24)),
                'Hours': Math.floor((t / (1000 * 60 * 60)) % 24),
                'Minutes': Math.floor((t / 1000 / 60) % 60),
                'Seconds': Math.floor((t / 1000) % 60)
            };
        }
    }

    function getTime() {
        var t = new Date();
        return {
            'Total': t,
            'Hours': t.getHours() % 12,
            'Minutes': t.getMinutes(),
            'Seconds': t.getSeconds()
        };
    }

    function Clock(countdown, callback) {
        countdown = countdown ? new Date(Date.parse(countdown)) : false;
        callback = callback || function () {
        };
        var updateFn = countdown ? getTimeRemaining : getTime;
        this.el = document.createElement('div');
        this.el.className = 'flip-clock';
        var trackers = {},
            t = updateFn(countdown),
            key, timeinterval;
        for (key in t) {
            if (key === 'Total') {
                continue;
            }
            trackers[key] = new CountdownTracker(key, t[key]);
            this.el.appendChild(trackers[key].el);
        }
        var i = 0;

        function updateClock() {
            timeinterval = requestAnimationFrame(updateClock);
            // throttle so it's not constantly updating the time.
            if (i++ % 10) {
                return;
            }
            var t = updateFn(countdown);
            if (t.Total < 0) {
                cancelAnimationFrame(timeinterval);
                for (key in trackers) {
                    trackers[key].update(0);
                }
                callback();
                return;
            }
            for (key in trackers) {
                trackers[key].update(t[key]);
            }
        }

        setTimeout(updateClock, 500);
    }

    var deadline = new Date("Mar 17, 2020 00:00:01");
    var c = new Clock(deadline, function () {
        
    });
    document.getElementById('countdown_block').appendChild(c.el);
