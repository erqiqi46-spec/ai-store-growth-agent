import { ShotCard } from "@/components/director/ShotCard";

const shots = [
  {
    shot_order: 1,
    shot_name: "拍门头",
    shoot_location: "店门口",
    duration_seconds: 3,
    how_to_shoot: "手机竖着拿，站稳，把店名拍清楚。",
    what_to_say: "不用说话。",
    subtitle_text: "成都这家火锅店，老顾客一直回头"
  },
  {
    shot_order: 2,
    shot_name: "拍锅底",
    shoot_location: "火锅桌旁边",
    duration_seconds: 5,
    how_to_shoot: "手机靠近一点，不要碰到锅，慢慢从左拍到右。",
    what_to_say: "老板说：我们家锅底每天现炒。",
    subtitle_text: "锅底每天现炒"
  }
];

export default function DirectorPage() {
  return (
    <>
      <h1 className="page-title">AI导演</h1>
      <div className="grid">
        {shots.map((shot) => <ShotCard shot={shot} key={shot.shot_order} />)}
      </div>
    </>
  );
}
