type Shot = {
  shot_order: number;
  shot_name: string;
  shoot_location: string;
  duration_seconds: number;
  how_to_shoot: string;
  what_to_say: string;
  subtitle_text: string;
};

export function ShotCard({ shot }: { shot: Shot }) {
  return (
    <div className="card">
      <h2>镜头{shot.shot_order}：{shot.shot_name}</h2>
      <p><b>拍哪里：</b>{shot.shoot_location}</p>
      <p><b>拍多久：</b>{shot.duration_seconds}秒</p>
      <p><b>怎么拍：</b>{shot.how_to_shoot}</p>
      <p><b>说什么：</b>{shot.what_to_say}</p>
      <p><b>字幕：</b>{shot.subtitle_text}</p>
    </div>
  );
}
