# Introducing GPT-Live-1.2 with full-duplex video | OpenAI

Source: https://openai.com/index/introducing-gpt-live-1-2

# Introducing GPT-Live-1.2 with full-duplex video | OpenAI
URL: https://openai.com/index/introducing-gpt-live-1-2
Published: 2026-12-18

Introducing GPT-Live-1.2 with full-duplex video | OpenAI
December 18, 2026
# Introducing GPTâLiveâ1.2 with full-duplex video
A new voice model that can listen, speak, and seeâall at the same time
Weâre introducing GPTâLiveâ1.2, our smartest and most natural-sounding voice model yet, with native support for full-duplex video.
With GPTâLiveâ1.2, **ChatGPT can listen, speak, and see all at once** with the same natural back-and-forth youâre used to with earlier GPTâLive models. Live video is particularly useful for things like step-by-step guidance, proactive feedback, and translating written text. For example, you can point your camera at furniture youâre assembling and get live updates during each step of the process, or translate street signage while traveling abroad.
Youâre always in control of what ChatGPT sees â the camera is only active when you turn on live video to ask questions about the world around you. You can also share your phone screen with ChatGPT and talk through whatâs currently visible, like a car insurance form youâre filling out or finding your way around a new app.
GPTâLiveâ1.2 is now the default voice model for Plus, Pro, Business, and Enterprise users in ChatGPT, and includes live video and screen sharing on iOS and Android. It also powers voice in Codex and calls with your dot. GPTâLiveâ1.2 Quip is the default voice model for Free and Go users in ChatGPT. It brings better intelligence than GPTâLiveâ1.1 alongside improved audio perception and instruction following to our most accessible plans. Weâre also launching 15 new voices in English (UK, India, Australia, Ireland), Egyptian Arabic, Mandarin Chinese, Spanish (Spain), and Turkish, bringing a total of 41 unique voices across 11 languages to ChatGPT.
Developers can now use GPTâLiveâ1.2 in the OpenAI API, including full-duplex video capabilities. Weâre also launching 10 new voices in the API across Turkish, Mandarin, Spanish, Korean, Egyptian Arabic, and Indian Englishâbringing the total number of API voices you can choose to 40.
## Native full-duplex video
GPTâLiveâ1 introduced a full-duplex audio architecture, allowing the model to listen and speak at the same time. GPTâLiveâ1.2 extends this architecture to live video â enabling the model to listen, speak, and **see** all at once.
During voice conversations in ChatGPT, the model continuously processes speech and video frames from your camera or shared phone screen. At the same time, it determines when to speak or when to delegate more complex reasoning tasks to our frontier models. This lets the model do things like troubleshoot hardware issues, translate written text, or give visual feedback, all in real time.
Play video
## Improved intelligence and naturalness
GPTâLiveâ1.2 is much better at reasoning through what youâve said and following your instructions, including things like how detailed responses should be and when and how it should chime in. Conversations also feel more natural and expressive, with more authentic and consistent accents across a wide range of languages. Even in noisy environments, it can distinguish between speakers, keep track of who said what, and recognize when itâs being addressed.
## Evaluations
GPTâLiveâ1.2 scored higher than or tied every other model we evaluated on 4 out of 5 video benchmarks.
GPTâLiveâ1.2 also scored higher than every other model on 4 out of 5 voice benchmarks.
All scores in both tables are percentages. A dash means we donât report a comparable score.
## Show ChatGPT what you see
Live video in ChatGPT enables use cases that werenât possible with voice alone. ChatGPT can now see the world around you and proactively respond to what it sees in real-time, making it particularly useful for answering questions, solving problems with step-by-step guidance, learning with proactive feedback, and translating written text.
**Answer questions about the world around you**
ChatGPT can help you follow your curiosity and answer questions about your surroundings. You can point it at a plant you want to identify, a city landmark you want to learn more about, or a parking sign youâre trying to decipher.
To use live video in ChatGPT, start a voice conversation and click the video icon in the top right corner. Once a live video session has started, you can have a conversation with ChatGPT about what your camera sees.
**Troubleshoot problems with step-by-step guidance**
ChatGPT can also guide you through solving everyday problems, such as troubleshooting a broken dishwasher, replacing a flat tire, or learning a new recipe. Show it what you see, and it can walk you through what to do step-by-step.
**Learn something new**
Full-duplex video lets ChatGPT listen, speak, and see simultaneously, so it can proactively chime in when it makes sense. During an intensive yoga session, it could react at the very moment when your form in a specific pose starts to waver.
**Translate written text**
When traveling somewhere you donât speak the language, ChatGPT with live video can be particularly helpful with translating restaurant menus, navigating street signage, or explaining museum signs.
**Share your screen**
Screen sharing lets you talk to ChatGPT about an app, document, or anything else on your phone screen. For example, if youâre exploring a new app or trying to change an unfamiliar phone setting, you can share your screen and have ChatGPT guide you through it as you go.
To share your screen, open the + menu during a voice conversation and select âShare screen.â
## Build audio-visual agents with the OpenAI API
GPTâLiveâ1.2 with live video is available in the OpenAI API, enabling developers to build voice agents that can hear, speak, and see at the same time. For example, an agent can guide a customer through connecting the right cables on a new router, while a software agent can follow a userâs shared screen and walk them through creating their first dashboard.
For more control over the pace of conversation, developers can also adjust how quickly the model responds with the new `speech\_eagerness` parameter. Turn it up for faster back-and-forth exchanges, or down to give users more time to pause and think.
> â GPTâLiveâ1.2 has made Fin Voice noticeably more reliable. In our tests, it reduced hallucinations in voice generation by an order of magnitude and improved answer reliability by about 20% compared to GPTâLiveâ1.1.â
âAlihan Zihna, Staff Machine Learning Scientist, Fin
> â What impressed us about GPTâLiveâ1.2 was how reliably it turned conversation into action. In our tests, GPTâLiveâ1.2 successfully delegated 79 of 80 spoken requests to Breeze for action in the CRM.â
âMehmet Aydar, Software Engineer, HubSpot
> â We gave Aidan, our AI employee, a virtual clicker to coordinate live browser actions while leading a call. What impressed us about GPTâLiveâ1.2 was how naturally it timed those actions to the conversation, clicking at the right moment without breaking flow. In our early tests, Aidan got that timing right 94% of the time, a significant leap from what we saw with GPTâLiveâ1.1.â
âBridget Ma, Member of Technical Staff, Sable
> â Our customers talk to Mike, noonâs voice shopping assistant, the way theyâd talk to a person - in their own language and changing their minds mid-sentence. In our tests, GPTâLiveâ1.2 was faster, handled interruptions and corrections cleanly, and was noticeably more accurate with Arabic numbers across dialects, so customers get exactly what they asked for.â
âManeeha Ejaz, Lead PM â Applied AI, noon E-Commerce
* Fin
* HubSpot
* Sable
* noon
## Building on our commitment to empower everyone
One of the most meaningful applications of realtime AI models is empowering people with disabilities. Skydiveâ  is a recent example of how AI can help those with limited mobility navigate their computers and get things done using only their voice. Similarly, GPTâLiveâ1.2 with live video can help people who are blind or have low vision navigate the world more independently.
Be My Eyes is an app that connects people who are blind or have low vision with sighted volunteers and AI-powered visual assistance. They have been testing GPTâLiveâ1.2 to help users get real-time guidance about their surroundings and complete everyday tasks with confidence.
> â Be My Eyes is on a mission to make the world more accessible to people who are blind or have low vision. GPTâLiveâ1.2 gives people greater independence in everyday life â by helping a parent work through homework with their child, offering feedback on an outfit or makeup for a night out with friends, or letting someone know when their taxi pulls up.â
âMike Buckley, CEO, Be My Eyes
> â The way I approach makeup as a blind person has always, always been to research the life out of whatever look I'm trying out. Today, live video walked me through a lighter smoky eye. I've never done one that minimal before, and this was a brand new selection of eyeshadow colors. It guided me correctly, advised me on very light product placement because pressed powder is a nightmare, and it made sure I was symmetrical. There has been no model that can react quickly enough to do this before. I'm so impressed. More than that, I am deeply moved. I've avoided eyeshadow palettes for my whole life. This will change people's lives who have never had this freedom before.â
âDanielle, Be My Eyes user## Safety
GPTâLiveâ1.2 builds on the safety training and safeguards of our previous voice models and introduces additional protections designed specifically for live video. We trained the model to recognize cues from video inputs and take potential risks into account when responding.
We expanded our audio safety evaluations to better reflect everyday conversations, including how the model handles sensitive topics and interacts with teens.
For video, we added video-input safety training and developed new evaluations using both filmed and synthetic footage.
GPTâLiveâ1.2 outperformed GPTâLiveâ1.1 on most of our audio safety evaluations. It also outperformed Advanced Voice Mode on our video safety evaluations. GPTâLiveâ1.2 Quip was broadly on par with the safety performance of GPTâLiveâ1.1 Quip. You can read more about safety testing in the GPTâLive 1.2 system cardâ (opens in a new window).
## Availability & limitations
GPTâLiveâ1.2 is now the default voice model in ChatGPT, Codex, and Dots for all Plus, Pro, Business, and Enterprise users. GPTâLiveâ1.2 Quip is now the default voice model for Free and Go users in ChatGPT.
Live video and screen sharing are now available in ChatGPT on iOS and Android for all Plus, Pro, Business, and Enterprise users. These features are no longer powered by Advanced Voice, which we retired earlier this month.
Developers can build with GPTâLiveâ1.2 in the OpenAI API. See our developer documentationâ (opens in a new window) for implementation details and examples.
While using live video, the model may make mistakes, such as missing quick movements, misreading small text, or claiming you completed a step you actually skipped. Weâll continue to work on improving the live video experience over time.
## Author
OpenAI
## Evaluation notes
1. 1. For video, unless otherwise noted, competitor scores are sourced from their respective blog posts or original research papers. We evaluated Gemini Live Duplex 1 through the Gemini Live API with default system instructions and medium thinking level.
2. 2. ProactiveVideoQA, Charades, and RepCount-A follow the streaming evaluation protocols described by Thinking Machines Lab.
3. 3. Gemini 4 Live reports results only on the WEB+EGO subset of ProactiveVideoQA. On the same subset, GPT-Live-1.2 scores 50.6%.
4. 4. We adapted AV-SpeakerBench for streaming evaluation by synthesizing speech for the instructions, questions, and answer choices and streaming each video with its original audio.
5. 5. For voice, we used published scores from Artificial Analysisâ (opens in a new window) and Ï-benchâ (opens in a new window). We ran additional evaluations to fill gaps. An asterisk (\*) marks our runs on non-OpenAI models.
6. 6. On Ï-Entityâ (opens in a new window) (passÂ³), a task passes only if the model captures the correct name, email address or other detail in all three audio conditions.
7. 7. We gave interruptions and backchannelsâ (opens in a new window) equal weight.
8. 8. We gave side conversations and background speechâ (opens in a new window) equal weight.
OpenAI Â© 2015â2026 Your privacy choices
