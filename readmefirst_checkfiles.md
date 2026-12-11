python3 skills/build_rules.py
python3 skills/build_manifest.py
python3 skills/build_manifest.py --check
python3 build/plan.py \
  --film film7 \
  --idea "نفس الصخرة: واحد بينفّذ لحد ما الصخرة تلفّ وتمشي، والتاني واقف يخطط والصخرة مابتتحركش" \
  --hook "لوحتين، نفس الصخرة، وعدّاد أيام شغال من أول ثانية" \
  --source-video jpj3u8o8pv0 \
  --source-views 13932201 \
  --source-structure "counter comparison: two stacked panels, continuous day counter 1..100, square stone morphs into rolling sphere, 0 hard cuts, payoff 80-86%, blurred end card at 96%" \
  --cite "story-and-hook/L22,story-and-hook/L26,story-and-hook/L27,edit-and-rhythm/L16,drawing-and-colour/L2,character-design/L1,lighting/L1,movement-and-animation/L1,movement-and-animation/L3"
python3 build/film7.py --lang ar
python3 build/motion_qa.py out/film7.mp4 --strip
python3 gate.py out/film7.mp4 --source build/film7.py --plan build/plans/film7.plan.json
python3 build/score.py --profile profiles/jpj3u8o8pv0.json --film out/film7.mp4 --captions 0 --payoff 20.0 --end-card-text "تابع للمزيد"

python3 skills/build_rules.py
python3 skills/build_manifest.py
python3 skills/build_manifest.py --check
python3 build/film7.py --lang ar
python3 build/motion_qa.py out/film7.mp4 --strip
python3 gate.py out/film7.mp4 --source build/film7.py --plan build/plans/film7.plan.json
python3 build/score.py --profile profiles/jpj3u8o8pv0.json --film out/film7.mp4 --captions 0 --payoff 20.0 --end-card-text "تابع للمزيد"