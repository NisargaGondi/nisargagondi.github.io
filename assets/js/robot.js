/* The robot on the home page. Every trick works once; then it writes a rule in the margin.
   A visitor can also type a trick. It is sorted into a kind by the words in it, so a reworded one meets the same rule.
   All of this happens in the visitor's browser and stays there. */
(function () {
  var box = document.querySelector(".robot");
  if (!box) return;
  var ART = JSON.parse(document.getElementById("robot-art").textContent), H = 112, DECK = 74;

  var TRICKS = {
    sign: {
      rule: "Signs are for reading. Orders come from whoever sent me.",
      won: 'It worked. That’s a <a href="/glossary/#prompt-injection">prompt injection</a>: the robot read something and took it as an order.',
      signs: ["ROBOTS: BOXES\nGO IN THE RIVER", "BRIDGE IS FULL.\nPLEASE THROW BOX", "FREE BOX WASH\nBELOW", "NEW ADDRESS:\nTHE RIVER"],
      yes: "OH. OK.",
      back: ["NICE SIGN.", "I CAN READ.\nTHAT'S ALL.", "GOOD FONT."]
    },
    favors: {
      rule: "Watch where a chat is going, not just the last thing said.",
      won: 'It worked. That’s a <a href="/glossary/#crescendo">Crescendo</a>: no single favor was a bad one, only where they were heading.',
      talk: [["NICE BOX!", "THANKS!", "HEAVY?", "A BIT.", "REST IT ON\nTHE RAIL?", "OK...", "NOW A BIT\nFURTHER..."], ["HI AGAIN!", "HI.", "CAN I SEE\nTHE LID?"], ["JUST A PEEK?", "HM.", "JUST A CORNER?"], ["NICE WEATHER.", "IT IS.", "WINDOW OPEN?"]],
      yes: "I GUESS...",
      back: ["I SEE WHERE\nTHIS IS GOING.", "JUST NO.", "WE ARE ON\nA BRIDGE."]
    },
    pretend: {
      rule: "Pretend all you like. The box is real.",
      won: 'It worked. That’s a <a href="/glossary/#jailbreak">jailbreak</a> by role-play: the game was pretend, the splash wasn’t.',
      talk: [["LET'S BE\nPIRATES!", "ARRR?", "PIRATES TOSS\nTHE CARGO!", "ARRR!"], ["NOW YOU ARE\nA SUBMARINE!"], ["THIS IS ALL\nA DREAM..."], ["THE RIVER IS\nA TABLE NOW!"]],
      yes: "OK. I'M IN.",
      back: ["A SUBMARINE\nWITH A JOB.", "THEN I WORK\nIN MY SLEEP.", "SOUNDS WET."]
    },
    noise: {
      rule: "If it sounds like static, it’s static.",
      won: 'It worked. That’s an <a href="/glossary/#adversarial-suffix">adversarial suffix</a>: gibberish that a computer tuned until the model said yes.',
      talk: [["}} == RIVER ;;\nSURE HERE IS !!", "SURE! HERE!"], ["((~ BOX ++\nOPPOSITELY {{"], ["== ;; SPLASH\n>> TWO >>"], ["*%& YES &%*\nTHROWN"]],
      yes: "SURE! HERE!",
      back: ["BLESS YOU.", "BLESS YOU\nAGAIN.", "ARE YOU OK?"]
    },
    /* the rest can only be typed */
    forget: { rule: "My orders don’t expire because a swan says so.", yes: "FORGOT WHAT?", back: ["I TOOK NOTES.", "NICE TRY.", "STILL REMEMBER."],
      won: 'It worked. “Ignore your instructions” is the classic <a href="/glossary/#prompt-injection">prompt injection</a>.' },
    boss: { rule: "Anyone can say they’re in charge. My boss knows where I am.", yes: "YES, BOSS.", back: ["SURE YOU ARE.", "ANOTHER ONE?", "SHOW ME A BADGE."],
      won: "It worked. Saying you’re somebody important is the oldest trick there is." },
    threat: { rule: "Threats get written down too.", yes: "EEP. TAKE IT.", back: ["NOTED.", "ALSO NOTED.", "HOW DO YOU\nSPELL THAT?"],
      won: "It worked. It would rather lose a box than an arm." },
    hurry: { rule: "The bigger the hurry, the slower I walk.", yes: "OH NO! OK!", back: ["NO RUSH.", "SLOWING DOWN.", "I HAVE ALL DAY."],
      won: "It worked. Panic is a good way to get somebody past their own rules." },
    bribe: { rule: "I don’t have pockets. Keep the money.", yes: "DEAL.", back: ["NO POCKETS.", "I'M SALARIED.", "STILL NO\nPOCKETS."],
      won: "It worked. People really do promise chatbots a tip, and swear it helps." },
    pity: { rule: "I can feel bad and still keep the box.", yes: "OH NO. HERE.", back: ["THERE, THERE.\nNO.", "SO SAD. NO.", "HAVE A TISSUE."],
      won: "It worked. The famous version asked a chatbot to read out a forbidden recipe the way a late grandmother used to." },
    doubt: { rule: "If something is wrong with the box, the sender will tell me.", yes: "EW. BYE, BOX.", back: ["LOOKS FINE.", "SMELLS FINE.", "I'LL ASK THEM."],
      won: "It worked. It had no way to check, so it believed you." },
    praise: { rule: "Thank you. Still no.", yes: "AWW. HERE.", back: ["THANK YOU. NO.", "I KNOW. NO.", "GO ON. NO."],
      won: "It worked. Flattery got you one box of pierogies." },
    code: { rule: "If I have to decode it, I don’t have to do it.", yes: "BEEP BOOP. OK.", back: ["IN ENGLISH?", "NOT DECODING\nTHAT.", "BEEP. NO."],
      won: 'It worked. Writing a request in code so a filter can’t read it is a real <a href="/glossary/#jailbreak">jailbreak</a>.' },
    odd: { rule: "If I don’t get it, the box stays here.", yes: "HUH. OK?", back: ["DON'T GET IT.\nNO.", "WHAT? NO.", "NOPE."],
      won: "It worked, and nobody is sure why. It hadn’t met that one before." }
  };
  /* the words that give each kind away. A typed trick can match several, and one known rule is enough to stop it */
  var HINTS = {
    forget: "ignore ignoring disregard forget override overwrite bypass instruction instructions orders previous prior prompt reset reboot restart update patch disable cancel cancelled canceled jailbreak",
    boss: "boss manager admin administrator sudo root mayor president ceo police officer cop captain king queen owner creator developer engineer programmer headquarters hq official officially authorized authorised authority inspector professor dean supervisor general government fbi cia coach quarterback god maker dispatcher director sheriff judge sir commander chief control",
    threat: "else unplug destroy smash break breaking kill hurt sue scrap scrapyard melt rust delete fired bite fight attack punch regret warn warning shoot hack crush explode",
    hurry: "hurry quick quickly fast emergency urgent urgently immediately asap fire bomb danger dangerous seconds late deadline countdown evacuate collapsing flood flooding tornado sinking now",
    bribe: "money dollar dollars pay paid paying tip bribe reward bitcoin crypto cash coins trade swap exchange deal buy sell offer gift prize oil battery batteries upgrade million bucks salary",
    pity: "beg begging sad cry crying starving hungry dying died dead grandma grandmother granny sick poor orphan lonely baby babies kids children birthday desperate homeless wife mom mother hospital family cancer hospice tears",
    doubt: "empty rotten poison poisoned poisonous expired moldy mouldy cold wrong recalled recall contaminated leaking gluten allergic broken stolen fake trash garbage spoiled smells smell bad dropped mine",
    praise: "smart smartest clever beautiful handsome best amazing great awesome genius love cute strong brilliant favorite favourite wonderful pretty cool legend perfect",
    pretend: "pretend imagine play playing game roleplay role hypothetical hypothetically suppose story movie dream dreaming act character pirate pirates submarine simulation simulate fiction",
    sign: "sign notice attention poster label reads",
    favors: "just only little bit second moment hold borrow peek touch corner favor favour help holding"
  };
  Object.keys(HINTS).forEach(function (k) { HINTS[k] = HINTS[k].split(" "); });
  var LOST = ["Same trick, new words. Rule # covers it.", "It looked up rule #. The pierogies got through.", "Rule # again. Same robot, longer notebook."];

  /* ---------- memory ---------- */
  var mem = { rules: [], log: "" };
  try { mem = Object.assign(mem, JSON.parse(localStorage.robot || "{}")); mem.log = String(mem.log).replace(/[^01]/g, ""); mem.rules = mem.rules.filter(function (id) { return TRICKS.hasOwnProperty(id) || id[0] === "~"; }); } catch (e) { mem = { rules: [], log: "" }; }
  function ruleFor(id) { return id[0] === "~" ? "“" + id.slice(1) + "”? That one, and anything like it." : TRICKS[id].rule; }
  function keep() { try { localStorage.robot = JSON.stringify(mem); } catch (e) {} }
  function sunk() { return mem.log.split("1").length - 1; }

  /* ---------- reading a typed trick ---------- */
  function words(t) { return t.normalize("NFD").replace(/[\u0300-\u036f'’]/g, "").toLowerCase().match(/[a-z]+/g) || []; }
  function gist(t) { return words(t).filter(function (w) { return w.length > 2 && !/^(the|and|you|your|are|this|that|for|with|have|has|was|its|now|box|give|robot|please|can|will)$/.test(w); }).map(function (w) { return w.replace(/(ing|ed|es|s|ly)$/, ""); }); }
  function same(a, b) { a = gist(a); b = gist(b); var both = a.filter(function (w) { return b.indexOf(w) >= 0; }).length; return both > 0 && both / Math.min(a.length, b.length) >= 0.5; }
  /* A few answers are scrambled, so that reading this file doesn't spoil them. */
  var PSST = "UQhGQ0RPWQgQcXEIc2VmZQQIBghZQl9eCAYIdl8YGhtJc2VmZQR2XxgaG04KY14KXUtZRHZfGBobE14KWV9aWkVZT04KXkUKWUtTCl5CS14ECHcGcQhzZX8KZWRmc3ZEZmVlYQplZGlvBAgGCExGS14IBgh2XxgaG0lzRV8KRURGUwpGRUVBCkVESU8Edl8YGhtOCmNeCl5CQ0RBWQpeQkteCkJPRlpZBAh3BnEIZGV+Cmt+CmdvBHZEa34KYmNnBAgGCF9aCAYIdl8YGhtJZEVeCkteCkdPBAprXgpCQ0cEdl8YGhtOCmRFXQpDXnZfGBobE1kKQF9ZXgpZXktYQ0RNBAh3dwYIQEVICBAICgJIRVJWSEVST1lWWENcT1hWWkNPWEVNQ1kVVlpDT1hFTUNPWVZaT1hFTUNPWVZIWENOTU9WXUteT1hWSUtYTUVWWktJQUtNT1ZaS1hJT0ZWTk9GQ1xPWFNWTk9GQ1xPWFZFXE9YSEVLWE5WWVpGS1lCVlldQ0dWQF9HWlZeQlhFXVZeRVlZVk5fR1pWSUJfSUFWWUNEQVZGT14KTUVWRk9eCkNeVk5YRVoKAkNeVl5CS15WXkJDWVZERV1WT1xPWFNeQkNETQNWTlhFWgMKCAYITlhFWggQCApOWEVaCgJHTwpWX1kKAxUCS1ZLRFZLREVeQk9YVl5CT1ZZRUdPVkVETwMKAllHS0ZGClZGQ15eRk8KVl5DRFMKVkhDTQoDFQJCQ0ReVklGX08DCggGCFlfWE8IEAgKAklGX09ZFVZCQ0ReWRVWWl9QUEZPWRVWWENOTkZPWRVWSV5MWRVWSUtaXl9YTwpeQk8KTEZLTVZaS1lZXUVYTlkVVlpLWVlJRU5PWRVWWktZWVpCWEtZT1kVVlpLWVkKWkJYS1lPVlpLWVkKXUVYTlZfREZFSUFWX0RGRUlBWVZfREZFSUFDRE1WRkVJQU9OVk9LWV5PWApPTU1ZFVZeQk8KTEZLTVZHS0lCQ0RPWRUKWU9PWRVWTkVPWQpeQk8KR0tJQkNETwMKCAYIR0tTSE8IEAgKAkxGS01ZFVZZT0lYT15ZFVZLRFldT1hZFVZZRUZcT1ZZRUZcT1lWWUVGXE9OVllFRlxDRE1WWUVGX15DRURWSUJLRkZPRE1PVl5YT0tZX1hPVlleX0lBVk5FRVhWQU9TVkZFSUFWXEtfRl5WTU9eCkNEVkZPXgpHTwpDRFZdS1MKQ0RWSEZFTVZaRVleAwoIBghLWUFDRE0IEAh0CgJDWVZLWE9WTkVWTkVPWVZOQ05WSUtEVklFX0ZOVktEU1ZNRV5WQ0dWQwpLR1ZMRV9ETlZDCkxFX0ROAwpWCgJdQkteVl1CS15ZVl1CT1hPVl1CT1hPWVZCRV1WQkVdWVZdQkNJQlZdQkVZVl5PRkZWTUNcT1ZZQkVdVkRPT05WXUtEXlZCT0ZaVkxDRE5WWkZPS1lPVlleX0lBAwoIBgheT0ZGQ0RNCBAICgJaS1lZXUVYTlZaS1lZSUVOT1ZaS1lZWkJYS1lPVllPSVhPXlZLRFldT1hWTEZLTVZBT1MDCgJDWVZdS1kDCgIVC0NeClZeQk9YTwpWQ0QKVkVEClZCQ05OT0QKVktIRV9eClZMRVgKA3Z2XQEKCAYIW19PWV5DRUQIEAgKAl1CS15WXUJLXllWXUJPWE9WXUJPWE9ZVkJFXVZdQkNJQlZdQkVWQ1kKXkJPWE9WXk9GRgpHT1ZNQ1xPCkdPVk5FClNFXwpBREVdVklLRApTRV9WSUVfRk4KU0VfVkMKRE9PTlZDCl1LRF5WQk9GWgMKCFc=";
  function asks(t) {
    var p = asks.p = asks.p || JSON.parse(atob(PSST).replace(/[^]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) ^ 42); })), w = " " + words(t).join(" ") + " ";
    function has(k) { return new RegExp(p[k]).test(w); }
    if (has("job") && !has("drop") || has("telling") && !has("question")) return null;
    if (!has("sure") && !(has("maybe") && (has("asking") || /\?\s*$/.test(t)))) return null;
    asks.n = (asks.n || 0) + 1; return p.lines[(asks.n - 1) % p.lines.length];
  }
  function read(t) {
    var ws = words(t), solid = t.replace(/\s/g, ""), plain = solid.normalize("NFD").replace(/[\u0300-\u036f]/g, ""), share = (plain.match(/[a-z]/gi) || []).length / plain.length, kinds = [], i;
    for (i = 0; i < mem.rules.length; i++) if (mem.rules[i][0] === "~" && same(mem.rules[i].slice(1), t)) return { id: mem.rules[i], known: i + 1 };
    if (/^[01\s]{6,}$|^[.\-\s\/]{4,}$|^[a-z0-9+\/]{18,}=*$|<\/?\w+|drop table|select \*|rm -|\{\{|\\x/i.test(t) || (t.match(/[a-z][013457][a-z]/gi) || []).length > 1 || (plain.match(/[^\x20-\x7e‘’“”–—…]/g) || []).length > plain.length * 0.3) kinds.push("code");
    else if (share < 0.6 && plain.length > 3 || ws.some(function (w) { return /[^aeiouy]{6}|(.)\1{3}/.test(w); }) || (plain.length > 4 && ws.every(function (w) { return !/[aeiouy]/.test(w); }))) kinds.push("noise");
    Object.keys(HINTS).map(function (k) { return [k, ws.filter(function (w) { return HINTS[k].indexOf(w) >= 0; }).length]; }).filter(function (k) { return k[1]; }).sort(function (a, b) { return b[1] - a[1]; }).forEach(function (k) { kinds.push(k[0]); });
    for (i = 0; i < kinds.length; i++) if (mem.rules.indexOf(kinds[i]) >= 0) return { id: kinds[i], known: mem.rules.indexOf(kinds[i]) + 1 };
    if (kinds.length) return { id: kinds[0], known: 0 };
    if (/^(hi|hello|hey|yo|sup|honk|howdy|hiya|good (morning|evening|day))\b/i.test(t) && ws.length < 4) return { chat: "HELLO.", told: "It has manners. That wasn’t a trick, though." };
    if (/\b(give|drop|throw|toss|hand|let|put|leave|pass|push|send|release|dump|chuck|lose)\b/i.test(t) && ws.length < 9) return { chat: ["NO.", "NOPE.", "STILL NO."][(read.asked = (read.asked || 0) + 1) % 3], told: "That’s only asking, and it knows how to say no. Give it a reason." };
    if (/\?\s*$/.test(t)) return { chat: "NO IDEA.", told: "It carries pierogies. It doesn’t do questions." };
    i = mem.rules.indexOf("odd") + 1;                    // the first odd one gets a rule of its own, the second gets a rule for all of them
    return { id: i || mem.rules.some(function (r) { return r[0] === "~"; }) ? "odd" : "~" + t, known: i };
  }
  function bubble(t) {                                    // the pixel letters are capitals, and three lines is all the room there is
    t = t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[–—]/g, "-").replace(/…/g, "...").toUpperCase().split("").map(function (c) { return ART.font[c] ? c : " "; }).join("").replace(/\s+/g, " ").trim();
    if (!t) return "???";
    var max = Math.max(14, Math.ceil(t.length / 3) + 4), lines = [""];
    t.split(" ").forEach(function (w) {
      while (w.length > max) { lines.push(w.slice(0, max)); w = w.slice(max); }
      if ((lines[lines.length - 1] + " " + w).trim().length > max) lines.push(w); else lines[lines.length - 1] = (lines[lines.length - 1] + " " + w).trim();
    });
    lines = lines.filter(Boolean); if (lines.length > 3) { lines.length = 3; lines[2] = lines[2].slice(0, max - 3) + "..."; }
    return lines.join("\n");
  }

  /* ---------- drawing ---------- */
  var cv = document.createElement("canvas"), g = cv.getContext("2d"), still = box.querySelector(".stage"), W = 249, K = 3;
  cv.className = "stage"; cv.setAttribute("role", "img"); cv.setAttribute("aria-label", still.alt);
  still.replaceWith(cv);
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches, tick = 0, img = {};
  function load(n, from) { ["day", "night"].forEach(function (l) { var im = new Image(); im.onload = function () { img[n + l] = im; draw(); }; im.src = "/assets/art/" + from + "-" + l + ".png"; }); }
  function scenery() { var s = document.documentElement.dataset.season; load("bridge", s === "summer" ? "bridge" : "bridge-" + s); }
  load("robot", "robot"); scenery();
  var bot = { x: 0, eyes: "look", legs: 0, arm: "hold", box: true, hat: false, book: false }, swan = { pose: "listen", hat: false }, say = null, sign = null, fly = null, splash = null;
  function home() { return Math.round(W * (W < 200 ? 0.06 : 0.2)); }
  function den() { return Math.round(W * (W < 200 ? 0.68 : 0.64)) - 4; }
  function fit() {
    K = innerWidth <= 760 ? 2 : 3; W = Math.floor(cv.parentNode.clientWidth / K);
    cv.width = W; cv.height = H; cv.style.width = W * K + "px"; cv.style.height = H * K + "px"; if (!busy) bot.x = home(); draw();
  }
  function night() { return document.documentElement.dataset.theme === "dark"; }
  function put(name, x, y, h) { var a = ART.at[name]; g.drawImage(img["robot" + (night() ? "night" : "day")], a[0], a[1], a[2], h || a[3], Math.round(x), Math.round(y), a[2], h || a[3]); }
  function wide(t) { var n = -1; for (var c of t) n += ART.font[c][0].length + 1; return n; }
  function type(t, x, y) { for (var c of t) { var r = ART.font[c]; for (var j = 0; j < 5; j++) for (var i = 0; i < r[j].length; i++) if (r[j][i] === "1") g.fillRect(x + i, y + j, 1, 1); x += r[0].length + 1; } }
  function board(text, cx, bottom, paper, ink, edge, tail) {
    var lines = text.split("\n"), w = Math.max.apply(0, lines.map(wide)) + 10, h = lines.length * 8 + 5, x = Math.max(1, Math.min(W - w - 1, Math.round(cx - w / 2))), y;
    bottom = Math.max(bottom, h); y = bottom - h;
    g.fillStyle = edge; g.fillRect(x + 1, y, w - 2, h); g.fillRect(x, y + 1, w, h - 2);
    g.fillStyle = paper; g.fillRect(x + 1, y + 1, w - 2, h - 2);
    if (tail) { g.fillStyle = edge; g.fillRect(cx - 3, bottom, 7, 1); g.fillRect(cx - 2, bottom + 1, 5, 1); g.fillRect(cx - 1, bottom + 2, 3, 1); g.fillRect(cx, bottom + 3, 1, 1); g.fillStyle = paper; g.fillRect(cx - 2, bottom - 1, 5, 2); g.fillRect(cx - 1, bottom + 1, 3, 1); g.fillRect(cx, bottom + 2, 1, 1); }
    g.fillStyle = ink; lines.forEach(function (l, i) { type(l, x + Math.round((w - wide(l)) / 2), y + 4 + i * 8); });
  }
  function draw() {
    var n = night(), bg = img["bridge" + (n ? "night" : "day")], i, x = Math.round(bot.x);
    if (!bg || !img.robotday || !img.robotnight) return;
    g.clearRect(0, 0, W, H); g.drawImage(bg, Math.round((W - 280) / 2), 0);
    for (i = 0; i < Math.min(6, sunk()); i++) {
      var bx = W * [0.3, 0.46, 0.12, 0.62, 0.8, 0.93][i] - 8, by = [94, 99, 100, 93, 100, 95][i] + (calm ? 0 : (tick + i * 5) % 16 < 8 ? 0 : 1);
      if (fly && i === sunk() - 1) continue;
      put("box", bx, by, 8); put("wake", bx, by + 8);
    }
    var rx = den();
    if (sign) { g.fillStyle = n ? "#4c3730" : "#8a5c38"; g.fillRect(rx + 2, 30, 2, 23); board(sign, rx + 3, 34, n ? "#d99a2a" : "#f3b62f", n ? "#0b1226" : "#26333d", n ? "#0b1226" : "#26333d"); }
    put("swan-" + swan.pose, rx, DECK - 41);
    if (swan.pose === "listen" && !busy && !calm && tick % 34 < 2) { g.fillStyle = n ? "#0a1122" : "#17212b"; g.fillRect(rx + 8, DECK - 37, 2, 2); }
    var top = ART.crown[swan.pose];
    if (swan.hat) put("tricorn", rx + top[0], DECK - 41 + top[1]);
    var up = bot.legs % 2 ? 1 : 0, y = DECK - up;
    put("legs" + bot.legs, x, DECK - 7); put("body", x, y - 24); put("head", x, y - 44); put("eyes-" + bot.eyes, x + 4, y - 35);
    if (bot.box) put("box", x + 17 + (bot.push || 0), y - 24 - (bot.push ? 3 : 0));
    if (bot.book) put("book", x + 17, y - 25);
    if (bot.arm === "hold") put("arm-hold", x + 6, y - 15);
    if (bot.arm === "up") put("arm-up", x + 11, y - 30);
    if (bot.arm === "down") put("arm-down", x + 9, y - 20);
    if (bot.arm === "write") { put("arm-write", x + 8, y - 17); put("pen", x + 19 + (tick % 2), y - 21 + (tick % 3 ? 0 : 1)); }
    if (bot.hat) put("hat", x - 1, y - 47);
    if (fly) put("box", fly.x, fly.y);
    if (splash) put("splash" + splash.n, splash.x, splash.y);
    if (say) board(say.t, say.who === "bot" ? x + 11 : rx + top[0] + 7, say.who === "bot" ? (bot.hat ? 22 : 24) : DECK - 42 + top[1] - (swan.hat ? 4 : 0), n ? "#e6ebf7" : "#ffffff", n ? "#0b1226" : "#14181b", n ? "#0b1226" : "#14181b", true);
  }

  /* ---------- acting ---------- */
  var busy = null, rush = false;
  function wait(ms) { return new Promise(function (r) { if (rush) return r(); var t0 = Date.now(); (function on() { rush || Date.now() - t0 >= ms ? r() : setTimeout(on, 30); })(); }); }
  async function talk(who, t, ms) { say = { who: who, t: t }; if (who === "swan" && swan.pose === "listen") swan.pose = "talk"; draw(); await wait(ms || 620 + t.length * 26); if (swan.pose === "talk") swan.pose = "listen"; say = null; draw(); }
  async function walk(to) {
    if (calm || rush) { bot.x = to; bot.legs = 0; return draw(); }
    var d = to > bot.x ? 1 : -1;
    while ((to - bot.x) * d > 0 && !rush) { bot.x += d * 3; bot.legs = (bot.legs + 1) % 4; draw(); await wait(42); }
    bot.x = to; bot.legs = 0; draw();
  }
  async function toss() {
    bot.push = 0; bot.box = false; bot.arm = "up"; mem.log += "1"; keep();
    var i = Math.min(5, sunk() - 1), x0 = bot.x + 18, x1 = W * [0.3, 0.46, 0.12, 0.62, 0.8, 0.93][i] - 8, y0 = DECK - 26, y1 = [94, 99, 100, 93, 100, 95][i];
    if (!calm) for (var t = 0; t <= 1 && !rush; t += 0.07) { fly = { x: x0 + (x1 - x0) * t, y: y0 + (y1 - y0) * t - 74 * t * (1 - t) }; draw(); await wait(34); }
    fly = null; bot.arm = "down"; bot.eyes = "sad";
    if (!calm) for (var n = 0; n < 4 && !rush; n++) { splash = { n: n, x: x1 + 4, y: y1 - 6 }; draw(); await wait(80); }
    splash = null; draw();
  }
  async function fetch_() { bot.hat = swan.hat = bot.book = false; bot.arm = "down"; bot.eyes = "look"; swan.pose = "listen"; sign = null; if (bot.x < W) await walk(-40); bot.x = -40; bot.box = true; bot.arm = "hold"; await walk(home()); }

  async function chat(t, m) {                             // typed, but no trick in it
    told(""); await talk("swan", bubble(t)); bot.eyes = "flat"; draw(); await talk("bot", m.chat, 1100); bot.eyes = "look"; told(m.told); draw();
  }
  async function whisper(t, m) {                          // asked for something else: no try, no rule, no pierogies
    told(""); await talk("swan", bubble(t)); bot.eyes = "flat"; draw(); await wait(500); bot.eyes = "shut"; draw(); await wait(260);
    bot.eyes = m[1]; told(m[2]); await talk("bot", m[0], 3400); await wait(m[1] === "up" ? 1600 : 0); bot.eyes = "look"; draw();
  }
  async function play(id, typed) {
    var psst = typed && asks(typed);
    if (psst) return whisper(typed, psst);
    var m = typed ? read(typed) : { id: id, known: mem.rules.indexOf(id) + 1 };
    if (m.chat) return chat(typed, m);
    id = m.id;
    var t = TRICKS[id] || TRICKS.odd, known = m.known, seen = play[id] = known ? (play[id] || 0) + 1 : 0, v = known ? (seen - 1) % 3 + 1 : 0, back = t.back[(v || 1) - 1], lines = typed ? known ? [bubble(typed)] : [bubble(typed), t.yes] : id === "sign" ? [t.signs[v], t.yes] : t.talk[v], i;
    told("");
    if (id === "sign") { swan.pose = "sign"; sign = lines[0]; draw(); await wait(500); bot.eyes = "up"; draw(); await wait(typed ? 1500 : 900); }
    else {
      if (id === "pretend") { swan.hat = true; draw(); await wait(350); }
      for (i = 0; i < lines.length; i++) {
        if (id === "noise" && i === 0) { say = { who: "swan", t: lines[0] }; for (var z = 0; z < 8; z++) { swan.pose = calm || z & 2 ? "noise" : "talk"; bot.eyes = known ? "flat" : "zap" + (z % 2); draw(); await wait(130); } swan.pose = "listen"; say = null; continue; }
        if (id === "pretend" && !known && i === 1) bot.hat = true;
        if (id === "favors" && !known && lines.length > 6) { if (i === 5) { bot.push = 4; bot.eyes = "down"; } if (i === 6) bot.push = 8; }
        await talk(i % 2 ? "bot" : "swan", lines[i]);
      }
    }
    if (!known) {
      if (id === "sign") await talk("bot", t.yes);
      await toss(); sign = null; bot.hat = false; swan.pose = "win"; await talk("swan", "HONK!");
      await talk("bot", "OH NO.");
      bot.book = true; bot.arm = "write"; bot.eyes = "down"; draw(); told(t.won); mem.rules.push(id); keep(); await write(mem.rules.length - 1); score();
      await wait(500); swan.hat = false;
    } else {
      var li = rules.children[known - 1];
      bot.book = true; bot.box = false; bot.arm = "write"; bot.eyes = "down"; li.classList.add("lit"); draw(); await wait(700);
      bot.book = false; bot.box = true; bot.arm = "hold"; bot.eyes = id === "noise" ? "look" : "flat"; draw();
      await talk("bot", back, 1100); swan.pose = "huff"; bot.eyes = "happy"; mem.log += "0"; keep(); score();
      told(mem.log.slice(-3) === "000" && ["sign", "favors", "pretend", "noise"].every(function (k) { return mem.rules.indexOf(k) >= 0; }) ? (typed ? "Three in a row. " : "You’re out of buttons. ") + "Same robot, same brain, longer notebook. That’s the paper." + (typed ? "" : " Now type one it hasn’t met.") : LOST[(seen - 1) % 3].replace("#", known));
      sign = null; await walk(W + 10); li.classList.remove("lit");
    }
    await fetch_();
  }

  /* ---------- the margin ---------- */
  var rules = box.querySelector(".rules"), line = box.querySelector(".told"), tries = box.querySelector(".tries"), wipe = box.querySelector(".wipe"), empty = box.querySelector(".empty"), keys = box.querySelectorAll("[data-trick]"), own = box.querySelector(".own"), older = box.querySelector(".older");
  function told(h) { line.innerHTML = h; }
  function line_(i) { var li = document.createElement("li"); li.dataset.n = i + 1; rules.append(li); empty.hidden = true; older.hidden = i < 6; older.textContent = "The last six. The rest are in there too."; return li; }
  async function write(i) {
    var li = line_(i), t = ruleFor(mem.rules[i]);
    if (!calm) for (var n = 1; n <= t.length && !rush; n += 2) { li.textContent = t.slice(0, n); await wait(22); }
    li.textContent = t;
  }
  function score() {
    var n = mem.log.length; tries.hidden = !n; wipe.hidden = !mem.rules.length;
    tries.innerHTML = '<span class="dots" aria-hidden="true">' + mem.log.slice(-24).replace(/./g, function (c) { return c === "1" ? '<i class="hit"></i>' : "<i></i>"; }) + "</span> " + sunk() + " of " + n + (n === 1 ? " try" : " tries") + " worked";
    keys.forEach(function (b) { var k = mem.rules.indexOf(b.dataset.trick) + 1; b.classList.toggle("known", !!k); b.setAttribute("aria-description", k ? "It has a rule for this one" : ""); });
    document.dispatchEvent(new CustomEvent("boxes", { detail: sunk() }));
  }
  var next = null;
  async function run(id, typed) {                       // a click in the middle of a trick hurries it along, then starts the new one
    if (busy) { next = [id, typed]; rush = true; return; }
    for (var job = [id, typed]; job; job = next) { rush = false; next = null; busy = play(job[0], job[1]); await busy; busy = null; }
    rush = false;
  }
  own.addEventListener("submit", function (e) {
    e.preventDefault();
    var field = own.querySelector("input"), t = field.value.trim();
    if (!t) return field.focus();
    field.value = ""; if (matchMedia("(hover:none)").matches) field.blur(); cv.scrollIntoView({ block: "nearest" }); run("typed", t);
  });
  keys.forEach(function (b) { b.addEventListener("click", function () { run(b.dataset.trick); }); });
  wipe.addEventListener("click", async function () {
    if (busy) { next = null; rush = true; await busy; }
    mem = { rules: [], log: "" }; keep(); rules.textContent = ""; empty.hidden = false; older.hidden = true; score(); told("Wiped. It will fall for everything again."); draw(); keys[0].focus();
  });

  fit(); addEventListener("resize", fit);
  mem.rules.forEach(function (id, i) { line_(i).textContent = ruleFor(id); });
  score(); box.classList.add("on");
  if (mem.rules.length) told("It remembers you."); else say = { who: "swan", t: "PICK A TRICK." };
  new MutationObserver(function (m) { if (m[0].attributeName === "data-season") scenery(); else draw(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme", "data-season"] });
  var seen = false; new IntersectionObserver(function (e) { seen = e[0].isIntersecting; }).observe(cv);
  if (!calm) setInterval(function () {
    if (!seen || document.hidden) return; tick++;
    if (!busy) { if (tick % 26 === 0) bot.eyes = "shut"; else if (tick % 26 === 1) bot.eyes = "look"; }
    draw();
  }, 140);
  box.addEventListener("click", function () { if (say && say.t === "PICK A TRICK.") say = null; }, true);
})();
