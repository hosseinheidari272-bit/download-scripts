import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import {
  COURSES_CATALOG,
  GIT_REPOSITORIES,
  DIRECT_FILES_AND_INSTALLERS,
  OFFLINE_PYTHON_PACKAGES,
  API_KEYS,
  BUGFIX_ANATOMY,
} from '../data/catalogData';
import {
  generateCorePythonScript,
  generateMegaMultiMegabytePythonScript,
  generatePhoneDirectDownloadLinksTxt,
  DEFAULT_SCRIPT_CONFIG,
  MegaEditionSize,
} from './scriptGenerator';

test('catalog contains exact 63 videos (42 Roadmap including Phase 10 Specialist + 21 Microsoft GenAI)', () => {
  assert.equal(COURSES_CATALOG.length, 63);
  const roadmapVideos = COURSES_CATALOG.filter((v) => v.category === 'roadmap');
  const msVideos = COURSES_CATALOG.filter((v) => v.category === 'ms_genai');
  assert.equal(roadmapVideos.length, 42);
  assert.equal(msVideos.length, 21);
});

test('catalog contains all 12 Git repositories, 20 direct files, 65 Python packages, and 8 bugfixes', () => {
  assert.equal(GIT_REPOSITORIES.length, 12);
  assert.equal(DIRECT_FILES_AND_INSTALLERS.length, 20);
  assert.equal(OFFLINE_PYTHON_PACKAGES.length, 65);
  assert.equal(API_KEYS.length, 3);
  assert.equal(BUGFIX_ANATOMY.length, 8);
});

test('core Python script contains all 63 videos, valid Python True/False literals, and all 8 bug fixes', () => {
  const script = generateCorePythonScript(DEFAULT_SCRIPT_CONFIG);

  // Verify no JS boolean literals in dictionary definitions
  assert.ok(!script.includes(': true'), 'Script must not contain lowercase ": true"');
  assert.ok(!script.includes(': false'), 'Script must not contain lowercase ": false"');
  assert.ok(script.includes('"skipInMode4": True'));
  assert.ok(script.includes('"skipInMode4": False'));

  // Check paths
  assert.ok(script.includes(String.raw`D:\ai_project`));
  assert.ok(script.includes('subflow_persistent_translation_memory.json'));
  assert.ok(script.includes('PHONE_DIRECT_DOWNLOAD_LINKS.txt'));

  // Check API keys & models & AI Studio URLs
  for (const key of API_KEYS) {
    assert.ok(script.includes(key), `Missing API key ${key}`);
  }
  assert.ok(script.includes('https://aistudio.google.com/prompts/new_chat?model=gemini-3.5-flash'));
  assert.ok(script.includes('https://aistudio.google.com/prompts/new_chat?model=argon'));
  assert.ok(script.includes('fa-IR-FaridNeural'));

  // Check all 8 bugfixes in generated Python code
  assert.ok(script.includes('if SKIP_AUTOMATED_NETWORK:'));
  assert.ok(script.includes('while out_pos + hop_out + win_size <= out_len and in_pos + win_size < in_len:'));
  assert.ok(script.includes('except (KeyboardInterrupt, SystemExit):'));
  assert.ok(script.includes('KEYCODE_BACK'));
  assert.ok(script.includes('FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE'));
  assert.ok(script.includes('"--concurrent-fragments"'));
  assert.ok(script.includes('"--sub-lang"'));
  assert.ok(script.includes('"--ignore-errors"'));

  // Check all 63 video titles appear in the generated script
  for (const video of COURSES_CATALOG) {
    assert.ok(script.includes(video.title), `Missing video title in script: ${video.title}`);
  }
});

test('PHONE_DIRECT_DOWNLOAD_LINKS.txt generator includes GGUF models, installers, books, and repos', () => {
  const linksTxt = generatePhoneDirectDownloadLinksTxt();
  assert.ok(linksTxt.includes('DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf'));
  assert.ok(linksTxt.includes('OllamaSetup.exe'));
  assert.ok(linksTxt.includes('Mathematics_for_Machine_Learning_Official_Book.pdf'));
  assert.ok(linksTxt.includes('https://github.com/karpathy/nanoGPT.git'));
});

test('Core Python script executes with python3 -W error (zero SyntaxWarnings and zero runtime NameErrors)', () => {
  const tempBaseDir = fs.mkdtempSync(path.join(os.tmpdir(), 'ai_proj_core_'));
  const coreScript = generateCorePythonScript({
    ...DEFAULT_SCRIPT_CONFIG,
    baseDir: tempBaseDir,
  });
  const tempFile = path.join(tempBaseDir, 'ai_course_master_pipeline_core.py');
  fs.writeFileSync(tempFile, coreScript, 'utf8');

  try {
    const output = execFileSync(
      'python3',
      ['-W', 'error', tempFile],
      {
        input: '3\n',
        encoding: 'utf8',
      }
    );
    assert.ok(output.includes('سیستم جامع و خودکار دانلود، ترجمه و دوبله دوره هوش مصنوعی'));
    assert.ok(output.includes('[1] حالت تست'));
    assert.ok(output.includes('[4] حالت ویژه ویدیوها و ترجمه'));
  } finally {
    fs.rmSync(tempBaseDir, { recursive: true, force: true });
  }
});

test('All 3 Mega Editions (3.6 MB, 5.5 MB, 8.0 MB) generate distinct multi-MB sizes and execute cleanly with python3 -W error', () => {
  const editions: Array<{ key: MegaEditionSize; minBytes: number }> = [
    { key: '3.6', minBytes: 3_500_000 },
    { key: '5.5', minBytes: 5_400_000 },
    { key: '8.0', minBytes: 7_900_000 },
  ];

  for (const edition of editions) {
    const tempBaseDir = fs.mkdtempSync(path.join(os.tmpdir(), `ai_proj_${edition.key}_`));
    const megaScript = generateMegaMultiMegabytePythonScript({
      ...DEFAULT_SCRIPT_CONFIG,
      baseDir: tempBaseDir,
      megaEditionKey: edition.key,
      targetMegaSizeMB: parseFloat(edition.key),
    });

    const byteLength = Buffer.byteLength(megaScript, 'utf8');
    assert.ok(
      byteLength >= edition.minBytes,
      `Edition ${edition.key} MB expected >= ${edition.minBytes} bytes, got ${byteLength}`
    );

    const tempFile = path.join(tempBaseDir, 'ai_course_master_pipeline.py');
    fs.writeFileSync(tempFile, megaScript, 'utf8');

    try {
      // Execute the Mega script directly with python3 -W error and stdin "3\n"
      const output = execFileSync(
        'python3',
        ['-W', 'error', tempFile],
        {
          input: '3\n',
          encoding: 'utf8',
          maxBuffer: 25 * 1024 * 1024,
        }
      );
      assert.ok(
        output.includes('سیستم جامع و خودکار دانلود، ترجمه و دوبله دوره هوش مصنوعی'),
        `Edition ${edition.key} failed to run main menu`
      );
      assert.ok(
        output.includes(`دانشنامه جامع آفلاین ۵۷ درس (نسخه ${edition.key} MB)`),
        `Edition ${edition.key} failed to extract embedded offline encyclopedia`
      );
    } finally {
      fs.rmSync(tempBaseDir, { recursive: true, force: true });
    }
  }
});

test('Internal Python functions (fallback test subtitle, subtitle parser, WSOLA audio stretch, Windows console cleaner) execute cleanly under python3 -W error', () => {
  const tempBaseDir = fs.mkdtempSync(path.join(os.tmpdir(), 'ai_proj_funcs_'));
  const coreScript = generateCorePythonScript({
    ...DEFAULT_SCRIPT_CONFIG,
    baseDir: tempBaseDir,
  });
  const modFile = path.join(tempBaseDir, 'pipeline_mod.py');
  fs.writeFileSync(modFile, coreScript, 'utf8');

  const runnerCode = `
import sys, array
from pathlib import Path
sys.path.insert(0, r"${tempBaseDir}")
import pipeline_mod as pm

pm.configure_windows_console_utf8()
cleaned = pm.clean_console_text("گزینه‌های اصلی همه‌چیز")
assert isinstance(cleaned, str)

sub_path = Path(r"${tempBaseDir}") / "test_sub.en.srt"
pm.create_fallback_test_subtitle(sub_path, "PyTorch Tensors")
cues = pm.parse_and_deduplicate_subtitles(sub_path, max_cues=8)
assert len(cues) == 8, f"Expected 8 cues, got {len(cues)}"

samples = array.array("h", [int((i % 200) - 100) for i in range(24000)])
stretched = pm.time_stretch_wsola_pcm16(samples, 1.35, 24000)
assert len(stretched) > 10000
print("INTERNAL_PYTHON_FUNCS_OK")
`;

  try {
    const out = execFileSync('python3', ['-W', 'error', '-c', runnerCode], {
      encoding: 'utf8',
    });
    assert.ok(out.includes('INTERNAL_PYTHON_FUNCS_OK'));
  } finally {
    fs.rmSync(tempBaseDir, { recursive: true, force: true });
  }
});

test('All standalone public Python pipelines (dub_audit_and_auto_healer, network_sec, laptop_admin, cs50_healer, web_dev_healer, ai_and_network_dub_regenerator) compile with zero warnings and include 12x Studio TTS', () => {
  const publicDir = path.resolve(process.cwd(), 'public');
  const scripts = [
    'dub_audit_and_auto_healer.py',
    'network_sec_master_pipeline.py',
    'termux_network_sec_downloader.py',
    'laptop_admin_and_web_hosting_master_pipeline.py',
    'cs50_healer_and_completer.py',
    'web_dev_master_healer_and_upgrader.py',
    'ai_and_network_dub_regenerator.py',
  ];

  for (const scriptName of scripts) {
    const fullPath = path.join(publicDir, scriptName);
    assert.ok(fs.existsSync(fullPath), `Missing ${scriptName} in /public`);
    execFileSync('python3', ['-W', 'error', '-m', 'py_compile', fullPath], {
      encoding: 'utf8',
    });
    const content = fs.readFileSync(fullPath, 'utf8');
    assert.ok(
      content.includes('12') && (content.includes('BATCH_CONCURRENCY') || content.includes('max_workers=12')),
      `${scriptName} must configure 12 concurrent voices`
    );
  }

  // Verify pure ASCII .bat files to prevent Windows cmd.exe chcp 65001 byte-offset corruption
  const batFiles = [
    'RUN_DUB_HEALER.bat',
    'RUN_NETWORK_PIPELINE.bat',
    'RUN_LAPTOP_HOSTING_PIPELINE.bat',
    'RUN_CS50_HEALER.bat',
    'RUN_WEB_PROJECT_HEALER.bat',
    'RUN_AI_AND_NETWORK_DUB_REGENERATOR.bat',
  ];
  for (const batName of batFiles) {
    const batPath = path.join(publicDir, batName);
    const batContent = fs.readFileSync(batPath, 'utf8');
    // Check that all characters in .bat are standard ASCII (<= 127)
    for (let i = 0; i < batContent.length; i++) {
      assert.ok(
        batContent.charCodeAt(i) <= 127,
        `${batName} contains non-ASCII character at index ${i} which breaks cmd.exe byte offsets after chcp 65001`
      );
    }
  }
});

test('Dubbing Auditor and all course pipelines enforce 50 / 100 (>5h) / 150 (>15h) 10s checkpoints, 3 API keys, smart ((...)) preservation, and exact 8MB folder architecture', () => {
  const publicDir = path.resolve(process.cwd(), 'public');
  const tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'audit_8mb_arch_'));

  const pyTestScript = `
import sys
from pathlib import Path
sys.path.insert(0, r"${publicDir}")
import dub_audit_and_auto_healer as healer
import laptop_admin_and_web_hosting_master_pipeline as laptop_pipe
import network_sec_master_pipeline as net_pipe

# 1. Verify 50 / 100 (>5h) / 150 (>15h) 10-second checkpoint rule across all scripts
for mod in (healer, laptop_pipe, net_pipe):
    assert mod.get_checkpoint_count_for_duration(3600) == 50, "1h must use 50 checkpoints"
    assert mod.get_checkpoint_count_for_duration(5 * 3600) == 50, "5h exact must use 50 checkpoints"
    assert mod.get_checkpoint_count_for_duration(5 * 3600 + 60) == 100, ">5h must use 100 checkpoints"
    assert mod.get_checkpoint_count_for_duration(15 * 3600 + 60) == 150, ">15h must use 150 checkpoints"

# 2. Verify 3 API keys are present in all scripts
for mod in (healer, laptop_pipe, net_pipe):
    assert len(mod.API_KEYS) >= 3, f"{mod.__name__} must have at least 3 API_KEYS"

# 3. Verify smart (( ... )) handling:
#    a) When term inside (( ... )) is part of the sentence, it MUST be preserved (converted to phonetic) so educational meaning is not lost!
s1 = healer.normalize_persian_phonetics("برای تغییر درایو در ترمینال دستور ((cd /d)) را وارد کنید")
assert "سی‌دی" in s1 and "اسلش" in s1, f"Expected ((cd /d)) to be preserved phonetically, got: {s1}"

#    b) When the Persian equivalent is already written immediately before (( ... )), do not repeat it twice!
s2 = healer.normalize_persian_phonetics("ما از محیط پاورشل ((PowerShell)) استفاده می‌کنیم")
assert s2.count("پاورشل") == 1, f"Expected single mention of پاورشل, got: {s2}"

# 4. Verify exact 8MB AI Course folder layout resolution (ready/video_01 + to get/video_01.fa.srt)
phase_dir = Path(r"${tempDir}") / "1_Master_AI_Roadmap" / "Phase_01_Python_for_AI"
ready_vid = phase_dir / "ready" / "video_01"
to_get = phase_dir / "to get"
ready_vid.mkdir(parents=True, exist_ok=True)
to_get.mkdir(parents=True, exist_ok=True)

fa_srt = to_get / "video_01.fa.srt"
fa_srt.write_text("1\\n00:00:00,500 --> 00:00:04,500\\nدر این درس دستور ((cd /d)) را در پایتون بررسی می‌کنیم.\\n", encoding="utf-8-sig")

resolved = healer.resolve_lesson_paths_8mb_architecture(ready_vid, "video_01")
assert resolved["active_fa_srt"] == fa_srt, f"Expected {fa_srt}, got {resolved['active_fa_srt']}"
assert resolved["wav_path"] == ready_vid / "video_01_dubbed_fa.wav"

print("ALL_8MB_AUDIT_CHECKS_OK")
`;

  try {
    const out = execFileSync('python3', ['-W', 'error', '-c', pyTestScript], {
      encoding: 'utf8',
    });
    assert.ok(out.includes('ALL_8MB_AUDIT_CHECKS_OK'));
  } finally {
    fs.rmSync(tempDir, { recursive: true, force: true });
  }
});

test('CS50 and Web Dev v6.0 scripts enforce Real Persian Verification Gate, reject G2P English transliteration, archive safely into _ARCHIVE_EXTRA, and purge legacy dubs idempotently', () => {
  const publicDir = path.resolve(process.cwd(), 'public');
  const tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'cs50_web_v6_'));

  const pyTestScript = `
import sys
from pathlib import Path
sys.path.insert(0, r"${publicDir}")
import cs50_healer_and_completer as cs50
import web_dev_master_healer_and_upgrader as web

for mod in (cs50, web):
    # 1. Must REJECT raw untranslated English
    en_line = "Welcome to this computer science lecture about functions and variables"
    assert not mod.is_verified_persian_translation(en_line, en_line), f"{mod.__name__} accepted untranslated English!"
    assert not mod.is_verified_persian_translation(en_line, "Welcome to this lecture about توابع"), f"{mod.__name__} accepted mostly-English text!"

    # 2. Must REJECT bogus G2P transliteration of English (the exact old bug!)
    g2p_bogus = mod.normalize_persian_for_tts(en_line)
    assert not mod.is_verified_persian_translation(en_line, g2p_bogus), f"{mod.__name__} accepted G2P English transliteration: {g2p_bogus}"

    # 3. Must ACCEPT genuine Persian translation (even when technical terms remain)
    real_fa = "به این جلسه علوم کامپیوتر درباره توابع و متغیرها در Python خوش آمدید"
    assert mod.is_verified_persian_translation(en_line, real_fa), f"{mod.__name__} rejected genuine Persian!"

    # 4. Verify non-destructive archive_to_extra
    root = Path(r"${tempDir}") / mod.__name__
    root.mkdir(parents=True, exist_ok=True)
    extra_f = root / "short_clip.mp4"
    extra_f.write_bytes(b"short")
    arch_dir = root / "_ARCHIVE_EXTRA"
    moved = mod.archive_to_extra(extra_f, arch_dir, reason="test_short")
    assert moved is not None and moved.exists() and not extra_f.exists(), f"{mod.__name__} failed archive_to_extra"

# 5. Verify idempotent legacy purge on CS50
cs50_tmp = Path(r"${tempDir}") / "cs50_purge_test"
cs50.BASE_DIR = cs50_tmp
lec_dir = cs50_tmp / "cs50" / "01_CS50P_Python" / "Videos" / "video_01"
lec_dir.mkdir(parents=True, exist_ok=True)
old_wav = lec_dir / "sub_00_en_tarjome_dubbed.wav"
old_wav.write_bytes(b"oldbadwav")
old_fa = lec_dir / "video_00.fa.srt"
old_fa.write_text("old", encoding="utf-8")
old_mp4 = lec_dir / "video_00.mp4"
old_mp4.write_bytes(b"keepvideo")

cp = cs50.load_cs50_checkpoint()
cs50.purge_legacy_persian_audio_and_subtitles_once(cp)
assert not old_wav.exists(), "Legacy .wav must be purged"
assert not old_fa.exists(), "Legacy .fa.srt must be purged"
assert old_mp4.exists(), "Original .mp4 must NOT be deleted during purge"
assert cp["v6_reset_done"] is True

# Create a new v6 wav and verify second call is a no-op (idempotent auto-resume)
new_wav = lec_dir / "Lecture_00.fa.wav"
new_wav.write_bytes(b"newgoodwav")
cs50.purge_legacy_persian_audio_and_subtitles_once(cp)
assert new_wav.exists(), "Second call must NOT purge newly built v6 audio!"

print("ALL_V6_CS50_WEB_TESTS_OK")
`;

  try {
    const out = execFileSync('python3', ['-W', 'error', '-c', pyTestScript], {
      encoding: 'utf8',
    });
    assert.ok(out.includes('ALL_V6_CS50_WEB_TESTS_OK'));
  } finally {
    fs.rmSync(tempDir, { recursive: true, force: true });
  }
});



