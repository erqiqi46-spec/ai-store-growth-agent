"use client";

import { FormEvent, useMemo, useState } from "react";

type IndustryConfig = {
  persona: string;
  desc: string;
  direction: string;
  avoid: string;
  topic: string;
  audience: string;
  conversion: string;
  productWord: string;
};

const industryMap: Record<string, IndustryConfig> = {
  火锅店: {
    persona: "老板真诚型 IP",
    desc: "老板出镜讲真实经营、价格解释、顾客故事，适合建立信任。",
    direction: "少拍“锅底多香”，多拍“顾客为什么愿意来聚餐”。",
    avoid: "先少拍纯菜品堆叠、纯环境展示、没有人物的空镜头。",
    topic: "为什么我们不做最低价火锅套餐，但老顾客一直回来？",
    audience: "附近 3 公里正在找聚餐地方的年轻人、情侣和家庭顾客。",
    conversion: "评论“套餐”，领取今日团购和生日包间福利。",
    productWord: "套餐",
  },
  烧烤店: {
    persona: "夜宵朋友型 IP",
    desc: "老板像朋友一样讲食材、烟火气、深夜故事，适合拉近距离。",
    direction: "多拍下班后的真实场景、朋友聚会和老板招呼客人的瞬间。",
    avoid: "先少拍只有烤串特写、没有人和情绪的画面。",
    topic: "为什么很多老顾客下班后只来我们这桌烧烤？",
    audience: "附近下班想吃夜宵、聚会、喝点小酒的人。",
    conversion: "评论“夜宵”，领取双人套餐和到店福利。",
    productWord: "夜宵",
  },
  美容院: {
    persona: "专业陪伴型 IP",
    desc: "店长用专业但听得懂的话，讲皮肤问题、护理误区和真实变化。",
    direction: "多拍前后对比、顾客困扰、护理过程里的安心感。",
    avoid: "先少拍夸大承诺和过度美颜前后对比。",
    topic: "为什么同样做护理，有的人越做越稳，有的人一直踩坑？",
    audience: "附近想改善皮肤、怕被推销、希望有人认真分析的顾客。",
    conversion: "评论“检测”，领取一次皮肤分析名额。",
    productWord: "检测",
  },
  健身房: {
    persona: "教练陪练型 IP",
    desc: "教练用普通人能坚持的方法，帮顾客降低开始健身的压力。",
    direction: "多拍新手改变、动作纠错、下班后训练场景。",
    avoid: "先少拍高难度炫技和身材焦虑。",
    topic: "新手来健身房，第一周别急着练狠，先做这三件事。",
    audience: "附近想减脂、塑形、但怕坚持不了的新手。",
    conversion: "评论“体验”，领取一次基础体测和体验课。",
    productWord: "体验",
  },
  房产中介: {
    persona: "同城买房参谋 IP",
    desc: "像朋友一样讲板块、预算、避坑和真实看房逻辑。",
    direction: "多拍同城板块对比、预算建议、买房避坑。",
    avoid: "先少拍只喊房源便宜、没有判断依据的视频。",
    topic: "预算有限，第一次买房最容易踩的三个坑。",
    audience: "本地准备买房、换房、但不知道怎么选的人。",
    conversion: "评论“预算”，领取同城板块建议。",
    productWord: "预算",
  },
};

const fallbackConfig: IndustryConfig = {
  persona: "老板专业型 IP",
  desc: "老板或店长用真诚、专业、接地气的方式，把门店价值讲清楚。",
  direction: "多拍真实服务过程、顾客问题、员工日常和老板解释。",
  avoid: "先少拍空泛广告、硬广口号、只有门头和环境的画面。",
  topic: "为什么老顾客愿意反复选择我们这家店？",
  audience: "附近正在比较同类门店、想找靠谱选择的顾客。",
  conversion: "评论“福利”，领取今日到店福利。",
  productWord: "福利",
};

const industries = [
  "火锅店",
  "烧烤店",
  "餐饮店",
  "奶茶店",
  "美容院",
  "健身房",
  "房产中介",
  "汽修店",
  "教育培训机构",
];

export default function HomePage() {
  const [submitted, setSubmitted] = useState(false);
  const [storeName, setStoreName] = useState("老张火锅");
  const [industry, setIndustry] = useState("火锅店");
  const [city, setCity] = useState("成都");
  const [area, setArea] = useState("春熙路附近");
  const [price, setPrice] = useState("118");
  const [goal, setGoal] = useState("团购咨询变多");
  const [products, setProducts] = useState("牛油锅底、现切牛肉、生日包间、工作日套餐");
  const [problem, setProblem] = useState("不知道每天拍什么，拍出来像广告，评论区没人问套餐。");

  const config = industryMap[industry] ?? fallbackConfig;
  const score = Math.min(92, Math.max(76, 82 + (products.length % 9)));

  const shots = useMemo(
    () => [
      {
        name: "镜头1：拍门头",
        place: "站在店门口，把店名和门口拍清楚。",
        time: "3秒",
        how: "手机竖着拿，别晃，从门头慢慢推近一点。",
        say: `不用说话，字幕写：“${city}${area}这家${industry}，老顾客经常回来。”`,
      },
      {
        name: "镜头2：老板出镜",
        place: "站在店里光线最亮的位置。",
        time: "5秒",
        how: "看着镜头，像跟老朋友解释一样说。",
        say: "很多人问我们为什么不是最低价，其实我更在意顾客吃完愿不愿意再来。",
      },
      {
        name: "镜头3：拍主推产品",
        place: "拍你最想卖的产品或套餐。",
        time: "6秒",
        how: "从近处拍，手可以把产品端上桌，画面要有热气和动作。",
        say: "你看这几样，是我们回头客点得最多的。",
      },
      {
        name: "镜头4：拍顾客场景",
        place: "拍一桌正在用餐、体验或咨询的真实场景。",
        time: "7秒",
        how: "不要怼脸拍，拍手、背影、桌面和交流感就行。",
        say: "顾客真正记住的，不只是价格，还有这顿体验舒不舒服。",
      },
      {
        name: "镜头5：老板收尾",
        place: "回到老板出镜位置。",
        time: "5秒",
        how: "语速放慢，说清楚怎么领取福利。",
        say: `想看真实明细，在评论区打“${config.productWord}”，我发你今天的到店福利。`,
      },
    ],
    [area, city, config.productWord, industry],
  );

  const plan = [
    ["第1天", config.topic, "建立信任", `评论“${config.productWord}”`],
    ["第2天", "拍一次真实顾客到店场景", "让顾客看到氛围", "引导收藏"],
    ["第3天", "老板解释一个价格问题", "减少顾客犹豫", "评论领明细"],
    ["第4天", "员工日常：我们怎么准备开店", "增加真实感", "引导关注"],
    ["第5天", "拍一个老顾客常点组合", "种草主推产品", "引导团购"],
    ["第6天", "同城顾客最关心的三个问题", "解决顾虑", "私信预约"],
    ["第7天", "本周福利收尾提醒", "推动到店", "限时福利"],
  ];

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSubmitted(true);
    setTimeout(() => document.getElementById("report")?.scrollIntoView({ behavior: "smooth" }), 50);
  }

  return (
    <>
      <header className="topbar">
        <div className="nav">
          <div className="brand">
            <div className="mark">AI</div>
            <span>AI门店增长官</span>
          </div>
          <div className="links">
            <a href="#store-form">填写门店</a>
            <a href="#report">诊断报告</a>
            <a href="#director">今日拍摄</a>
            <a href="#plan">7天计划</a>
          </div>
        </div>
      </header>

      <section className="hero">
        <div className="hero-inner">
          <div>
            <p className="eyebrow">给实体店老板的 AI 运营总监</p>
            <h1>今天拍什么，怎么拍，怎么转化，一次告诉你。</h1>
            <p>不用懂算法，不用会剪辑。填写门店信息后，系统会给你一份老板能看懂、员工能照着拍的短视频增长方案。</p>
            <div className="hero-list">
              <div>门店诊断报告</div>
              <div>推荐老板 / 门店人设</div>
              <div>今日拍摄选题和分镜</div>
              <div>7天内容计划和转化话术</div>
            </div>
          </div>
          <div className="preview">
            <h2>生成后你会看到</h2>
            <div className="preview-line"><span>门店问题</span><b>内容太像广告，缺少信任感</b></div>
            <div className="preview-line"><span>推荐人设</span><b>老板真诚型 IP</b></div>
            <div className="preview-line"><span>今日选题</span><b>为什么老顾客一直回来吃？</b></div>
            <div className="preview-line"><span>转化动作</span><b>评论“套餐”领取福利</b></div>
            <span className="pill">本地 Demo，全部 mock 数据</span>
          </div>
        </div>
      </section>

      <main>
        <section id="store-form" className="section">
          <h2>先填写你的门店信息</h2>
          <p>填得越具体，生成的方案越像给你店里量身定做。</p>
          <form onSubmit={submit}>
            <div className="form-grid">
              <div>
                <label htmlFor="storeName">门店名称</label>
                <input id="storeName" value={storeName} onChange={(event) => setStoreName(event.target.value)} />
              </div>
              <div>
                <label htmlFor="industry">行业</label>
                <select id="industry" value={industry} onChange={(event) => setIndustry(event.target.value)}>
                  {industries.map((item) => <option key={item}>{item}</option>)}
                </select>
              </div>
              <div>
                <label htmlFor="city">城市</label>
                <input id="city" value={city} onChange={(event) => setCity(event.target.value)} />
              </div>
              <div>
                <label htmlFor="area">商圈 / 位置</label>
                <input id="area" value={area} onChange={(event) => setArea(event.target.value)} />
              </div>
              <div>
                <label htmlFor="price">人均客单价</label>
                <input id="price" value={price} onChange={(event) => setPrice(event.target.value)} />
              </div>
              <div>
                <label htmlFor="goal">现在最想要什么结果</label>
                <select id="goal" value={goal} onChange={(event) => setGoal(event.target.value)}>
                  <option>团购咨询变多</option>
                  <option>到店客流变多</option>
                  <option>私信预约变多</option>
                  <option>打造老板 IP</option>
                  <option>让员工也能拍</option>
                </select>
              </div>
              <div className="full">
                <label htmlFor="products">主推产品 / 服务</label>
                <textarea id="products" value={products} onChange={(event) => setProducts(event.target.value)} />
              </div>
              <div className="full">
                <label htmlFor="problem">你现在拍视频最头疼什么</label>
                <textarea id="problem" value={problem} onChange={(event) => setProblem(event.target.value)} />
              </div>
            </div>
            <div className="actions">
              <button className="primary" type="submit">生成我的门店增长方案</button>
              <span className="hint">本 Demo 不联网，不需要 API Key，不会保存你的信息。</span>
            </div>
          </form>
        </section>

        {submitted && (
          <>
            <section id="report" className="section">
              <h2>门店诊断报告</h2>
              <p>{storeName || "你的门店"}当前最应该解决的是：让同城顾客相信你、记住你、愿意来。</p>
              <div className="result-grid">
                <div className="mini-card success">
                  <h3>增长准备度</h3>
                  <div className="big-number">{score}</div>
                  <p>你已经有适合短视频的真实素材，缺的是稳定选题和拍摄方法。</p>
                </div>
                <div className="mini-card">
                  <h3>主要问题</h3>
                  <p>你现在不是没有素材，而是素材没有变成“顾客为什么要来”的理由。</p>
                  <div className="tag-row">
                    <span className="tag">选题不稳定</span>
                    <span className="tag">视频像广告</span>
                    <span className="tag">转化动作不清楚</span>
                  </div>
                </div>
                <div className="mini-card">
                  <h3>最大机会</h3>
                  <p>{city}同城用户更愿意看真实场景、老板解释和顾客故事。</p>
                  <div className="tag-row">
                    <span className="tag">同城流量</span>
                    <span className="tag">老板信任感</span>
                    <span className="tag">{goal}</span>
                  </div>
                </div>
              </div>
            </section>

            <section className="section">
              <h2>推荐人设和内容方向</h2>
              <p>不是让老板演戏，而是把你店里原本真实、有信任感的东西拍出来。</p>
              <div className="result-grid">
                <div className="mini-card">
                  <h3>{config.persona}</h3>
                  <p>{config.desc}</p>
                </div>
                <div className="mini-card">
                  <h3>内容方向</h3>
                  <p>{config.direction}</p>
                </div>
                <div className="mini-card warning">
                  <h3>先别拍什么</h3>
                  <p>{config.avoid}</p>
                </div>
              </div>
            </section>

            <section id="director" className="section">
              <h2>今日拍摄选题和脚本</h2>
              <p>为什么今天拍这个：它不是单纯展示产品，而是在帮顾客降低选择成本，更容易引发评论和私信。</p>
              <div className="mini-card">
                <h3>今日选题：{config.topic}</h3>
                <p><b>拍给谁看：</b>{config.audience}</p>
                <p><b>转化动作：</b>{config.conversion}</p>
              </div>
              <div className="shot-list">
                {shots.map((shot, index) => (
                  <article className="shot" key={shot.name}>
                    <div className="shot-index">镜头{index + 1}</div>
                    <div>
                      <h3>{shot.name}</h3>
                      <p><strong>拍哪里：</strong>{shot.place}</p>
                      <p><strong>拍多久：</strong>{shot.time}</p>
                      <p><strong>怎么拍：</strong>{shot.how}</p>
                      <p><strong>说什么：</strong>{shot.say}</p>
                    </div>
                  </article>
                ))}
              </div>
            </section>

            <section id="plan" className="section">
              <h2>7天运营计划</h2>
              <p>每天只拍一条，先把“选题稳定”和“同城咨询”跑起来。</p>
              <div className="plan-list">
                {plan.map((item) => (
                  <article className="plan-item" key={item[0]}>
                    <div className="day">{item[0]}</div>
                    <h3>{item[1]}</h3>
                    <p><b>目的：</b>{item[2]}</p>
                    <p><b>动作：</b>{item[3]}</p>
                  </article>
                ))}
              </div>
            </section>

            <section className="section">
              <h2>转化建议</h2>
              <p>短视频不是只看播放量，老板更应该看有没有人问、有没有人来。</p>
              <div className="result-grid">
                <div className="mini-card">
                  <h3>评论区引导</h3>
                  <p>置顶评论：想看真实明细，评论“{config.productWord}”，我发你今天的到店福利。</p>
                </div>
                <div className="mini-card">
                  <h3>私信回复</h3>
                  <p>您好，这是{storeName || "我们店"}今天的视频福利，我把明细和预约方式发您。</p>
                </div>
                <div className="mini-card">
                  <h3>老板每天看什么</h3>
                  <p>看评论里有没有“价格、地址、预约、想去、套餐”等词，而不只是看点赞。</p>
                </div>
              </div>
            </section>
          </>
        )}
      </main>

      <footer>AI门店增长官 Web Demo · 当前为 mock 演示版 · 未来可接入 DeepSeek、通义千问、豆包、Kimi、OpenAI 和真实数据库</footer>
    </>
  );
}
