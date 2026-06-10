const plan = [
  ["第1天", "为什么我们不做低价火锅套餐", "评论“套餐”领取真实菜单"],
  ["第2天", "老顾客生日为什么每年都来", "评论“生日”领取生日包间福利"],
  ["第3天", "服务员视角的一天", "评论“同城”领取到店小菜"],
  ["第4天", "老板说句实话：锅底为什么要现炒", "私信“锅底”看套餐明细"],
  ["第5天", "一桌套餐到底够不够吃", "评论“菜单”获取套餐清单"],
  ["第6天", "员工推荐本店隐藏吃法", "评论“吃法”领取蘸料搭配"],
  ["第7天", "本周顾客最常问的3个问题", "评论“问题”获取预约方式"]
];

export default function PlannerPage() {
  return (
    <>
      <h1 className="page-title">7天运营计划</h1>
      <div className="grid">
        {plan.map(([day, topic, action]) => (
          <div className="card" key={day}>
            <h2>{day}</h2>
            <p><b>选题：</b>{topic}</p>
            <p className="muted"><b>转化：</b>{action}</p>
          </div>
        ))}
      </div>
    </>
  );
}
