const http = require("http");

const port = 3000;

const html = String.raw`<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>AI门店增长官 Demo</title>
  <style>
    :root {
      --ink: #172033;
      --muted: #667085;
      --line: #d9e0ea;
      --bg: #f4f7fb;
      --panel: #ffffff;
      --brand: #0f766e;
      --brand-2: #155e75;
      --warm: #f59e0b;
      --soft: #ecfdf5;
      --danger: #b42318;
    }

    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0;
      font-family: Arial, "Microsoft YaHei", "PingFang SC", sans-serif;
      color: var(--ink);
      background: var(--bg);
      line-height: 1.65;
    }
    button, input, select, textarea { font: inherit; }

    .topbar {
      position: sticky;
      top: 0;
      z-index: 20;
      background: rgba(255, 255, 255, .92);
      border-bottom: 1px solid var(--line);
      backdrop-filter: blur(12px);
    }
    .nav {
      max-width: 1180px;
      margin: 0 auto;
      padding: 12px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
      font-weight: 800;
      color: #0b1220;
      white-space: nowrap;
    }
    .mark {
      width: 34px;
      height: 34px;
      border-radius: 8px;
      background: linear-gradient(135deg, var(--brand), var(--brand-2));
      color: white;
      display: grid;
      place-items: center;
      font-weight: 900;
    }
    .links {
      display: flex;
      gap: 6px;
      flex-wrap: wrap;
      justify-content: flex-end;
    }
    .links a {
      color: #344054;
      text-decoration: none;
      padding: 8px 10px;
      border-radius: 8px;
      font-size: 14px;
    }
    .links a:hover { background: #eef4f8; }

    .hero {
      background: #0b1220;
      color: white;
      padding: 54px 20px 34px;
    }
    .hero-inner {
      max-width: 1180px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: minmax(0, 1.05fr) minmax(320px, .95fr);
      gap: 34px;
      align-items: center;
    }
    .eyebrow {
      color: #99f6e4;
      font-weight: 800;
      margin: 0 0 10px;
    }
    h1 {
      margin: 0;
      font-size: clamp(34px, 5vw, 62px);
      line-height: 1.08;
      letter-spacing: 0;
    }
    .hero p {
      color: #d7e5ef;
      font-size: 18px;
      margin: 18px 0 0;
      max-width: 680px;
    }
    .hero-list {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
      margin-top: 24px;
    }
    .hero-list div {
      background: rgba(255,255,255,.08);
      border: 1px solid rgba(255,255,255,.12);
      border-radius: 8px;
      padding: 10px 12px;
      color: #edf7fb;
    }
    .preview {
      background: white;
      color: var(--ink);
      border-radius: 8px;
      padding: 18px;
      box-shadow: 0 18px 50px rgba(0,0,0,.25);
    }
    .preview h2 { margin: 0 0 10px; font-size: 20px; }
    .preview-line {
      display: flex;
      justify-content: space-between;
      gap: 12px;
      border-top: 1px solid #edf0f5;
      padding: 12px 0;
      font-size: 14px;
    }
    .preview-line:first-of-type { border-top: 0; }
    .pill {
      display: inline-flex;
      align-items: center;
      border-radius: 999px;
      padding: 3px 8px;
      font-size: 12px;
      font-weight: 800;
      background: #ecfdf5;
      color: #047857;
      white-space: nowrap;
    }

    main {
      max-width: 1180px;
      margin: 0 auto;
      padding: 24px 20px 60px;
    }
    .section {
      margin-top: 22px;
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 22px;
    }
    .section h2 {
      margin: 0 0 8px;
      font-size: 24px;
    }
    .section > p {
      margin: 0 0 18px;
      color: var(--muted);
    }
    .form-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 16px;
    }
    label {
      display: block;
      font-weight: 800;
      margin-bottom: 6px;
    }
    input, select, textarea {
      width: 100%;
      min-height: 44px;
      border: 1px solid #cfd6e4;
      border-radius: 8px;
      padding: 10px 12px;
      background: white;
      color: var(--ink);
    }
    textarea { min-height: 90px; resize: vertical; }
    .full { grid-column: 1 / -1; }
    .actions {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      margin-top: 18px;
    }
    .primary {
      border: 0;
      border-radius: 8px;
      background: var(--brand);
      color: white;
      padding: 12px 18px;
      font-weight: 900;
      cursor: pointer;
    }
    .primary:hover { background: #0b675f; }
    .hint { color: var(--muted); font-size: 14px; }

    .hidden { display: none; }
    .result-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 14px;
    }
    .mini-card {
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 16px;
      background: #fff;
    }
    .mini-card h3 { margin: 0 0 8px; font-size: 18px; }
    .big-number {
      font-size: 42px;
      line-height: 1;
      font-weight: 900;
      color: var(--brand);
      margin: 8px 0;
    }
    .tag-row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
    .tag {
      background: #eef6f6;
      color: #0f766e;
      padding: 5px 9px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 800;
    }
    .warning {
      background: #fff7ed;
      border-color: #fed7aa;
      color: #9a3412;
    }
    .success {
      background: #f0fdf4;
      border-color: #bbf7d0;
    }
    .shot-list, .plan-list {
      display: grid;
      gap: 12px;
    }
    .shot {
      display: grid;
      grid-template-columns: 90px 1fr;
      gap: 14px;
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 14px;
      background: white;
    }
    .shot-index {
      border-radius: 8px;
      background: #ecfdf5;
      color: #047857;
      display: grid;
      place-items: center;
      min-height: 72px;
      font-weight: 900;
    }
    .shot h3, .plan-item h3 { margin: 0 0 6px; }
    .shot p, .plan-item p, .mini-card p { margin: 6px 0; }
    .shot strong { color: #0b1220; }
    .plan-list {
      grid-template-columns: repeat(7, minmax(0, 1fr));
    }
    .plan-item {
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 14px;
      background: white;
      min-height: 180px;
    }
    .day {
      color: var(--brand);
      font-weight: 900;
      margin-bottom: 8px;
    }
    .footer-note {
      color: var(--muted);
      text-align: center;
      padding: 26px 20px 46px;
      font-size: 14px;
    }

    @media (max-width: 920px) {
      .hero-inner { grid-template-columns: 1fr; }
      .result-grid { grid-template-columns: 1fr; }
      .plan-list { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    @media (max-width: 640px) {
      .nav { align-items: flex-start; }
      .links { justify-content: flex-start; }
      .hero-list, .form-grid, .plan-list { grid-template-columns: 1fr; }
      .shot { grid-template-columns: 1fr; }
      .shot-index { min-height: 54px; }
    }
  </style>
</head>
<body>
  <div class="topbar">
    <div class="nav">
      <div class="brand"><div class="mark">AI</div><span>AI门店增长官</span></div>
      <div class="links">
        <a href="#store-form">填写门店</a>
        <a href="#report">诊断报告</a>
        <a href="#director">今日拍摄</a>
        <a href="#plan">7天计划</a>
      </div>
    </div>
  </div>

  <section class="hero">
    <div class="hero-inner">
      <div>
        <p class="eyebrow">给实体店老板的 AI 运营总监</p>
        <h1>今天拍什么，怎么拍，怎么转化，一次告诉你。</h1>
        <p>不用懂算法，不用会剪辑。填写门店信息后，系统会给你一份老板能看懂、员工能照着拍的短视频增长方案。</p>
        <div class="hero-list">
          <div>门店诊断报告</div>
          <div>推荐老板 / 门店人设</div>
          <div>今日拍摄选题和分镜</div>
          <div>7天内容计划和转化话术</div>
        </div>
      </div>
      <div class="preview">
        <h2>生成后你会看到</h2>
        <div class="preview-line"><span>门店问题</span><b>内容太像广告，缺少信任感</b></div>
        <div class="preview-line"><span>推荐人设</span><b>老板真诚型 IP</b></div>
        <div class="preview-line"><span>今日选题</span><b>为什么老顾客一直回来吃？</b></div>
        <div class="preview-line"><span>转化动作</span><b>评论“套餐”领取福利</b></div>
        <span class="pill">本地 Demo，全部 mock 数据</span>
      </div>
    </div>
  </section>

  <main>
    <section id="store-form" class="section">
      <h2>先填写你的门店信息</h2>
      <p>填得越具体，生成的方案越像给你店里量身定做。</p>
      <form id="growth-form">
        <div class="form-grid">
          <div>
            <label for="storeName">门店名称</label>
            <input id="storeName" value="老张火锅" placeholder="例如：老张火锅" />
          </div>
          <div>
            <label for="industry">行业</label>
            <select id="industry">
              <option>火锅店</option>
              <option>烧烤店</option>
              <option>餐饮店</option>
              <option>奶茶店</option>
              <option>美容院</option>
              <option>健身房</option>
              <option>房产中介</option>
              <option>汽修店</option>
              <option>教育培训机构</option>
            </select>
          </div>
          <div>
            <label for="city">城市</label>
            <input id="city" value="成都" placeholder="例如：成都" />
          </div>
          <div>
            <label for="area">商圈 / 位置</label>
            <input id="area" value="春熙路附近" placeholder="例如：春熙路附近、社区门口" />
          </div>
          <div>
            <label for="price">人均客单价</label>
            <input id="price" value="118" placeholder="例如：118" />
          </div>
          <div>
            <label for="goal">现在最想要什么结果</label>
            <select id="goal">
              <option>团购咨询变多</option>
              <option>到店客流变多</option>
              <option>私信预约变多</option>
              <option>打造老板 IP</option>
              <option>让员工也能拍</option>
            </select>
          </div>
          <div class="full">
            <label for="products">主推产品 / 服务</label>
            <textarea id="products" placeholder="例如：牛油锅底、现切牛肉、生日包间、工作日套餐">牛油锅底、现切牛肉、生日包间、工作日套餐</textarea>
          </div>
          <div class="full">
            <label for="problem">你现在拍视频最头疼什么</label>
            <textarea id="problem" placeholder="例如：不知道拍什么、拍了没人看、员工不会说">不知道每天拍什么，拍出来像广告，评论区没人问套餐。</textarea>
          </div>
        </div>
        <div class="actions">
          <button class="primary" type="submit">生成我的门店增长方案</button>
          <span class="hint">本 Demo 不联网，不需要 API Key，不会保存你的信息。</span>
        </div>
      </form>
    </section>

    <section id="report" class="section hidden">
      <h2>门店诊断报告</h2>
      <p id="report-subtitle">你的门店当前最应该解决的是：让同城顾客相信你、记住你、愿意来。</p>
      <div class="result-grid">
        <div class="mini-card success">
          <h3>增长准备度</h3>
          <div class="big-number" id="score">86</div>
          <p>你已经有适合短视频的真实素材，缺的是稳定选题和拍摄方法。</p>
        </div>
        <div class="mini-card">
          <h3>主要问题</h3>
          <p id="main-problem">视频容易拍成硬广告，顾客看完不知道为什么要来。</p>
          <div class="tag-row" id="problem-tags"></div>
        </div>
        <div class="mini-card">
          <h3>最大机会</h3>
          <p id="opportunity">把真实顾客场景拍出来，比单纯展示产品更容易拿到同城流量。</p>
          <div class="tag-row" id="opportunity-tags"></div>
        </div>
      </div>
    </section>

    <section id="persona" class="section hidden">
      <h2>推荐人设和内容方向</h2>
      <p>不是让老板演戏，而是把你店里原本真实、有信任感的东西拍出来。</p>
      <div class="result-grid">
        <div class="mini-card">
          <h3 id="persona-title">老板真诚型 IP</h3>
          <p id="persona-desc">老板出镜讲真实经营、价格解释、顾客故事，适合建立信任。</p>
        </div>
        <div class="mini-card">
          <h3>内容方向</h3>
          <p id="content-direction">少拍“我们很好吃”，多拍“顾客为什么选择我们”。</p>
        </div>
        <div class="mini-card warning">
          <h3>先别拍什么</h3>
          <p id="avoid-content">先少拍纯环境展示、纯菜品堆叠、没有人物的空镜头。</p>
        </div>
      </div>
    </section>

    <section id="director" class="section hidden">
      <h2>今日拍摄选题和脚本</h2>
      <p id="today-reason">今天先拍一条能带来咨询的内容，目标是让附近顾客愿意评论或私信。</p>
      <div class="mini-card">
        <h3 id="today-topic">今日选题：为什么我们不做最低价套餐，但老顾客一直回来？</h3>
        <p><b>拍给谁看：</b><span id="target-audience">附近 3 公里正在找聚餐地方的年轻人和家庭顾客。</span></p>
        <p><b>转化动作：</b><span id="conversion-action">让顾客评论“套餐”，你再发团购或预约福利。</span></p>
      </div>
      <div class="shot-list" id="shot-list"></div>
    </section>

    <section id="plan" class="section hidden">
      <h2>7天运营计划</h2>
      <p>每天只拍一条，先把“选题稳定”和“同城咨询”跑起来。</p>
      <div class="plan-list" id="plan-list"></div>
    </section>

    <section id="conversion" class="section hidden">
      <h2>转化建议</h2>
      <p>短视频不是只看播放量，老板更应该看有没有人问、有没有人来。</p>
      <div class="result-grid">
        <div class="mini-card">
          <h3>评论区引导</h3>
          <p id="comment-guide">置顶评论：想看套餐明细，评论“套餐”。</p>
        </div>
        <div class="mini-card">
          <h3>私信回复</h3>
          <p id="dm-guide">您好，这是今天的视频福利，发您套餐和预约方式。</p>
        </div>
        <div class="mini-card">
          <h3>老板每天看什么</h3>
          <p>看评论里有没有“价格、地址、预约、想去、套餐”等词，而不只是看点赞。</p>
        </div>
      </div>
    </section>
  </main>

  <div class="footer-note">AI门店增长官 Web Demo · 当前为本地 mock 演示版 · 未来可接入 DeepSeek、通义千问、豆包、Kimi、OpenAI 和真实数据库</div>

  <script>
    const $ = (id) => document.getElementById(id);

    const industryMap = {
      "火锅店": {
        persona: "老板真诚型 IP",
        desc: "老板出镜讲真实经营、价格解释、顾客故事，适合建立信任。",
        direction: "少拍“锅底多香”，多拍“顾客为什么愿意来聚餐”。",
        avoid: "先少拍纯菜品堆叠、纯环境展示、没有人物的空镜头。",
        topic: "为什么我们不做最低价火锅套餐，但老顾客一直回来？",
        audience: "附近 3 公里正在找聚餐地方的年轻人、情侣和家庭顾客。",
        conversion: "评论“套餐”，领取今日团购和生日包间福利。",
        productWord: "套餐"
      },
      "烧烤店": {
        persona: "夜宵朋友型 IP",
        desc: "老板像朋友一样讲食材、烟火气、深夜故事，适合拉近距离。",
        direction: "多拍下班后的真实场景、朋友聚会和老板招呼客人的瞬间。",
        avoid: "先少拍只有烤串特写、没有人和情绪的画面。",
        topic: "为什么很多老顾客下班后只来我们这桌烧烤？",
        audience: "附近下班想吃夜宵、聚会、喝点小酒的人。",
        conversion: "评论“夜宵”，领取双人套餐和到店福利。",
        productWord: "夜宵"
      },
      "美容院": {
        persona: "专业陪伴型 IP",
        desc: "店长用专业但听得懂的话，讲皮肤问题、护理误区和真实变化。",
        direction: "多拍前后对比、顾客困扰、护理过程里的安心感。",
        avoid: "先少拍夸大承诺和过度美颜前后对比。",
        topic: "为什么同样做护理，有的人越做越稳，有的人一直踩坑？",
        audience: "附近想改善皮肤、怕被推销、希望有人认真分析的顾客。",
        conversion: "评论“检测”，领取一次皮肤分析名额。",
        productWord: "检测"
      },
      "健身房": {
        persona: "教练陪练型 IP",
        desc: "教练用普通人能坚持的方法，帮顾客降低开始健身的压力。",
        direction: "多拍新手改变、动作纠错、下班后训练场景。",
        avoid: "先少拍高难度炫技和身材焦虑。",
        topic: "新手来健身房，第一周别急着练狠，先做这三件事。",
        audience: "附近想减脂、塑形、但怕坚持不了的新手。",
        conversion: "评论“体验”，领取一次基础体测和体验课。",
        productWord: "体验"
      },
      "房产中介": {
        persona: "同城买房参谋 IP",
        desc: "像朋友一样讲板块、预算、避坑和真实看房逻辑。",
        direction: "多拍同城板块对比、预算建议、买房避坑。",
        avoid: "先少拍只喊房源便宜、没有判断依据的视频。",
        topic: "预算有限，第一次买房最容易踩的三个坑。",
        audience: "本地准备买房、换房、但不知道怎么选的人。",
        conversion: "评论“预算”，领取同城板块建议。",
        productWord: "预算"
      }
    };

    function getConfig(industry) {
      return industryMap[industry] || {
        persona: "老板专业型 IP",
        desc: "老板或店长用真诚、专业、接地气的方式，把门店价值讲清楚。",
        direction: "多拍真实服务过程、顾客问题、员工日常和老板解释。",
        avoid: "先少拍空泛广告、硬广口号、只有门头和环境的画面。",
        topic: "为什么老顾客愿意反复选择我们这家店？",
        audience: "附近正在比较同类门店、想找靠谱选择的顾客。",
        conversion: "评论“福利”，领取今日到店福利。",
        productWord: "福利"
      };
    }

    function tags(items) {
      return items.map((item) => '<span class="tag">' + item + '</span>').join("");
    }

    function buildShots(data) {
      return [
        {
          name: "镜头1：拍门头",
          place: "站在店门口，把店名和门口拍清楚。",
          time: "3秒",
          how: "手机竖着拿，别晃，从门头慢慢推近一点。",
          say: "不用说话，字幕写：“' + data.city + data.area + '这家' + data.industry + '，老顾客经常回来。”"
        },
        {
          name: "镜头2：老板出镜",
          place: "站在店里光线最亮的位置。",
          time: "5秒",
          how: "看着镜头，像跟老朋友解释一样说。",
          say: "“很多人问我们为什么不是最低价，其实我更在意顾客吃完愿不愿意再来。”"
        },
        {
          name: "镜头3：拍主推产品",
          place: "拍你最想卖的产品或套餐。",
          time: "6秒",
          how: "从近处拍，手可以把产品端上桌，画面要有热气和动作。",
          say: "“你看这几样，是我们回头客点得最多的。”"
        },
        {
          name: "镜头4：拍顾客场景",
          place: "拍一桌正在用餐、体验或咨询的真实场景。",
          time: "7秒",
          how: "不要怼脸拍，拍手、背影、桌面和交流感就行。",
          say: "“顾客真正记住的，不只是价格，还有这顿饭吃得舒不舒服。”"
        },
        {
          name: "镜头5：老板收尾",
          place: "回到老板出镜位置。",
          time: "5秒",
          how: "语速放慢，说清楚怎么领取福利。",
          say: "“想看真实明细，在评论区打‘' + data.productWord + '’，我发你今天的到店福利。”"
        }
      ];
    }

    function buildPlan(data) {
      return [
        ["第1天", data.topic, "建立信任", "评论“" + data.productWord + "”"],
        ["第2天", "拍一次真实顾客到店场景", "让顾客看到氛围", "引导收藏"],
        ["第3天", "老板解释一个价格问题", "减少顾客犹豫", "评论领明细"],
        ["第4天", "员工日常：我们怎么准备开店", "增加真实感", "引导关注"],
        ["第5天", "拍一个老顾客常点组合", "种草主推产品", "引导团购"],
        ["第6天", "同城顾客最关心的三个问题", "解决顾虑", "私信预约"],
        ["第7天", "本周福利收尾提醒", "推动到店", "限时福利"]
      ];
    }

    function render(data) {
      $("report").classList.remove("hidden");
      $("persona").classList.remove("hidden");
      $("director").classList.remove("hidden");
      $("plan").classList.remove("hidden");
      $("conversion").classList.remove("hidden");

      $("report-subtitle").textContent = data.storeName + "当前最应该解决的是：让同城顾客相信你、记住你、愿意来。";
      $("score").textContent = data.score;
      $("main-problem").textContent = "你现在不是没有素材，而是素材没有变成“顾客为什么要来”的理由。";
      $("opportunity").textContent = data.city + "同城用户更愿意看真实场景、老板解释和顾客故事。";
      $("problem-tags").innerHTML = tags(["选题不稳定", "视频像广告", "转化动作不清楚"]);
      $("opportunity-tags").innerHTML = tags(["同城流量", "老板信任感", data.goal]);

      $("persona-title").textContent = data.persona;
      $("persona-desc").textContent = data.desc;
      $("content-direction").textContent = data.direction;
      $("avoid-content").textContent = data.avoid;

      $("today-topic").textContent = "今日选题：" + data.topic;
      $("target-audience").textContent = data.audience;
      $("conversion-action").textContent = data.conversion;
      $("today-reason").textContent = "为什么今天拍这个：它不是单纯展示产品，而是在帮顾客降低选择成本，更容易引发评论和私信。";

      $("shot-list").innerHTML = buildShots(data).map((shot, index) => (
        '<article class="shot">' +
          '<div class="shot-index">镜头' + (index + 1) + '</div>' +
          '<div>' +
            '<h3>' + shot.name + '</h3>' +
            '<p><strong>拍哪里：</strong>' + shot.place + '</p>' +
            '<p><strong>拍多久：</strong>' + shot.time + '</p>' +
            '<p><strong>怎么拍：</strong>' + shot.how + '</p>' +
            '<p><strong>说什么：</strong>' + shot.say + '</p>' +
          '</div>' +
        '</article>'
      )).join("");

      $("plan-list").innerHTML = buildPlan(data).map((item) => (
        '<article class="plan-item">' +
          '<div class="day">' + item[0] + '</div>' +
          '<h3>' + item[1] + '</h3>' +
          '<p><b>目的：</b>' + item[2] + '</p>' +
          '<p><b>动作：</b>' + item[3] + '</p>' +
        '</article>'
      )).join("");

      $("comment-guide").textContent = "置顶评论：想看真实明细，评论“" + data.productWord + "”，我发你今天的到店福利。";
      $("dm-guide").textContent = "私信回复：您好，这是" + data.storeName + "今天的视频福利，我把明细和预约方式发您。";

      location.hash = "report";
    }

    $("growth-form").addEventListener("submit", function(event) {
      event.preventDefault();
      const industry = $("industry").value;
      const config = getConfig(industry);
      const data = {
        storeName: $("storeName").value.trim() || "我的门店",
        industry,
        city: $("city").value.trim() || "本地",
        area: $("area").value.trim() || "附近",
        price: $("price").value.trim(),
        goal: $("goal").value,
        products: $("products").value.trim(),
        problem: $("problem").value.trim(),
        score: Math.min(92, Math.max(76, 82 + ($("products").value.length % 9))),
        ...config
      };
      render(data);
    });
  </script>
</body>
</html>`;

const server = http.createServer((req, res) => {
  const path = new URL(req.url, `http://${req.headers.host || "localhost"}`).pathname;

  if (path === "/health") {
    res.writeHead(200, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("ok");
    return;
  }

  if (path === "/__version") {
    res.writeHead(200, { "Content-Type": "application/json; charset=utf-8" });
    res.end(JSON.stringify({
      app: "ai-store-growth-agent-demo",
      version: "boss-demo-2026-06-10",
      htmlLength: html.length,
      hasBossButton: html.includes("生成我的门店增长方案"),
    }));
    return;
  }

  res.writeHead(200, {
    "Content-Type": "text/html; charset=utf-8",
    "Cache-Control": "no-store",
  });
  res.end(html);
});

server.on("error", (error) => {
  if (error.code === "EADDRINUSE") {
    console.error("\nPort 3000 is already in use. Close the old demo window or stop the old node process, then try again.");
  } else {
    console.error(error);
  }
  process.exit(1);
});

server.listen(port, () => {
  console.log("");
  console.log("AI Store Growth Agent demo is running.");
  console.log(`Open: http://localhost:${port}`);
  console.log("Press Ctrl + C to stop.");
  console.log("");
});
