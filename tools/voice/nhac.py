"""Nhạc nền theo không khí cảnh, bằng mô hình mở ACE-Step 1.5 (MIT), chạy trên máy thường. nhac.py [tên…]: đọc nhac/nhac.json, ghi nhac/<tên>.mp3. Bản nhạc dùng lại được cho mọi tập.
Biến môi trường: ACE = thư mục mã nguồn ACE-Step (có checkpoints/). Hai bước tách riêng cho đỡ tốn bộ nhớ: tạo dạng ẩn rồi giải ra tiếng.
THU=1,2,3 thử nhiều bản (mỗi số một bản), ghi TAKES/<tên>-<số>.mp3 để so; ưng bản nào thì ghi số đó vào ô "lan" trong nhac.json rồi chép tệp sang nhac/<tên>.mp3."""
import sys, os, json, subprocess, time
H = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(f'{H}/nhac/nhac.json')); T = os.environ.get('TAKES', '/tmp/takes'); os.makedirs(T, exist_ok=True); THU = [int(x) for x in os.environ.get('THU', '').split(',') if x]
viec = lambda names: [(n, k) for n in names for k in (THU or [J[n].get('lan', 5)])]
def an(names):
    import torch; sys.path.insert(0, os.environ['ACE']); import acestep.model_downloader as MD, acestep.core.generation.handler.init_service_downloads as DL
    for M in (MD, DL):
        if hasattr(M, 'check_main_model_exists'): M.check_main_model_exists = lambda *a, **k: True
    from acestep.handler import AceStepHandler; from acestep.inference import GenerationParams, GenerationConfig, generate_music
    h = AceStepHandler(); h.initialize_service(project_root=os.environ['ACE'], config_path='acestep-v15-turbo', device='cpu')
    class Xong(Exception): pass
    for n, s in viec(names):
        if os.path.exists(f'{T}/nhac-{n}-{s}.pt'): continue
        q = J[n]; t = time.time(); got = []; h.tiled_decode = lambda lat, *a, **k: (got.append(1), torch.save(lat.detach().float().cpu(), f'{T}/nhac-{n}-{s}.pt'), (_ for _ in ()).throw(Xong()))[0]
        try: generate_music(h, None, GenerationParams(caption=q['loi'], lyrics='[Instrumental]', instrumental=True, duration=float(q['dai']), bpm=q['bpm'], inference_steps=8, shift=3.0, seed=s, thinking=False, use_cot_metas=False, use_cot_caption=False, use_cot_language=False), GenerationConfig(batch_size=1, use_random_seed=False, seeds=[s], audio_format='wav'), save_dir=T + '/tam')
        except Xong: pass
        print('ẩn', n, s, bool(got), round(time.time() - t), 'giây', flush=True)
def giai(names):
    import torch, numpy as np; from diffusers.models import AutoencoderOobleck; v = AutoencoderOobleck.from_pretrained(os.environ['ACE'] + '/checkpoints/vae').eval(); C, O, HL, SR = 100, 12, v.hop_length, v.config.sampling_rate
    for n, s in viec(names):
        ra = f'{T}/{n}-{s}.mp3' if THU else f'{H}/nhac/{n}.mp3'
        if THU and os.path.exists(ra): continue
        z = torch.load(f'{T}/nhac-{n}-{s}.pt'); t = time.time(); out = []
        with torch.inference_mode():
            for i in range(0, z.shape[-1], C): a, b = max(0, i - O), min(z.shape[-1], i + C + O); y = v.decode(z[..., a:b]).sample[0]; out.append(y[:, (i - a) * HL:(i - a) * HL + (min(z.shape[-1], i + C) - i) * HL].clone())
        x = torch.cat(out, -1); x = (x / x.abs().max() * .9).T.numpy().astype(np.float32); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-ar', '44100', '-b:a', '160k', ra], input=x.tobytes(), check=True); print('nhạc', n, s, round(len(x) / SR, 1), 'giây, mất', round(time.time() - t), flush=True)
if __name__ == '__main__':
    N = sys.argv[1:] or list(J)
    if os.environ.get('BUOC') == 'an': an(N)
    elif os.environ.get('BUOC') == 'giai': giai(N)
    else: [subprocess.run([sys.executable, __file__, *N], env={**os.environ, 'BUOC': b}, check=True) for b in ('an', 'giai')]
