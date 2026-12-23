export type AmbientMode = "harbor" | "desert" | "vault";

/**
 * Deterministic white-noise sample generator used by procedural audio buffers.
 * Game/engine code must never use the nondeterministic random API; the same
 * seed and index must produce the same sample on every replay.
 */
export function deterministicNoiseSample(seed: number, index: number): number {
  let x = (Math.imul(seed | 0, 0x9e3779b1) ^ Math.imul(index | 0, 0x85ebca6b)) | 0;
  x ^= x >>> 16;
  x = Math.imul(x, 0x7feb352d);
  x ^= x >>> 15;
  x = Math.imul(x, 0x846ca68b);
  x ^= x >>> 16;
  return (x >>> 0) / 2147483648 - 1;
}

export function fillDeterministicNoise(data: Float32Array, seed: number): Float32Array {
  for (let i = 0; i < data.length; i++) data[i] = deterministicNoiseSample(seed, i);
  return data;
}

function ambientSeed(mode: AmbientMode): number {
  return mode === "harbor" ? 0x51a7 : mode === "desert" ? 0xd35e : 0x7a17;
}

export class ProceduralAudio {
  private ctx: AudioContext | null = null;
  private master: GainNode | null = null;
  private ambientGain: GainNode | null = null;
  private ambientSources: AudioNode[] = [];
  private muted = false;

  unlock(): void {
    if (this.ctx) {
      if (this.ctx.state === "suspended") void this.ctx.resume();
      return;
    }
    const Ctor = window.AudioContext ?? (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
    if (!Ctor) return;
    try {
      this.ctx = new Ctor();
      this.master = this.ctx.createGain();
      this.master.gain.value = this.muted ? 0 : 0.55;
      this.master.connect(this.ctx.destination);
    } catch {
      this.ctx = null;
    }
  }

  setMuted(muted: boolean): void {
    this.muted = muted;
    if (this.master && this.ctx) {
      this.master.gain.setTargetAtTime(muted ? 0 : 0.55, this.ctx.currentTime, 0.03);
    }
  }

  isMuted(): boolean {
    return this.muted;
  }

  tone(freq: number, duration = 0.12, type: OscillatorType = "sine", volume = 0.16, slideTo?: number): void {
    this.unlock();
    if (!this.ctx || !this.master) return;
    const now = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    if (slideTo !== undefined) osc.frequency.exponentialRampToValueAtTime(Math.max(20, slideTo), now + duration);
    gain.gain.setValueAtTime(0.0001, now);
    gain.gain.exponentialRampToValueAtTime(volume, now + 0.012);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);
    osc.connect(gain).connect(this.master);
    osc.start(now);
    osc.stop(now + duration + 0.03);
  }

  chord(freqs: number[], duration = 0.35, type: OscillatorType = "triangle", volume = 0.08): void {
    for (const f of freqs) this.tone(f, duration, type, volume);
  }

  noise(duration = 0.18, volume = 0.1, filterFreq = 900, type: BiquadFilterType = "bandpass"): void {
    this.unlock();
    if (!this.ctx || !this.master) return;
    const rate = this.ctx.sampleRate;
    const total = Math.max(1, Math.floor(rate * duration));
    const buffer = this.ctx.createBuffer(1, total, rate);
    const data = buffer.getChannelData(0);
    fillDeterministicNoise(data, Math.round(filterFreq) ^ Math.round(duration * 1000));
    const source = this.ctx.createBufferSource();
    source.buffer = buffer;
    const filter = this.ctx.createBiquadFilter();
    filter.type = type;
    filter.frequency.value = filterFreq;
    const gain = this.ctx.createGain();
    const now = this.ctx.currentTime;
    gain.gain.setValueAtTime(volume, now);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);
    source.connect(filter).connect(gain).connect(this.master);
    source.start(now);
  }

  startAmbient(mode: AmbientMode): void {
    this.unlock();
    if (!this.ctx || !this.master || this.ambientGain) return;
    this.ambientGain = this.ctx.createGain();
    this.ambientGain.gain.value = mode === "harbor" ? 0.055 : mode === "desert" ? 0.04 : 0.035;
    this.ambientGain.connect(this.master);

    const osc = this.ctx.createOscillator();
    osc.type = mode === "vault" ? "sine" : "sawtooth";
    osc.frequency.value = mode === "harbor" ? 55 : mode === "desert" ? 72 : 41;
    const filter = this.ctx.createBiquadFilter();
    filter.type = "lowpass";
    filter.frequency.value = mode === "vault" ? 260 : 180;
    osc.connect(filter).connect(this.ambientGain);
    osc.start();
    this.ambientSources.push(osc);

    const rate = this.ctx.sampleRate;
    const buffer = this.ctx.createBuffer(1, rate * 2, rate);
    const ch = buffer.getChannelData(0);
    fillDeterministicNoise(ch, ambientSeed(mode));
    const noise = this.ctx.createBufferSource();
    noise.buffer = buffer;
    noise.loop = true;
    const noiseFilter = this.ctx.createBiquadFilter();
    noiseFilter.type = "lowpass";
    noiseFilter.frequency.value = mode === "desert" ? 420 : 620;
    const noiseGain = this.ctx.createGain();
    noiseGain.gain.value = 0.25;
    noise.connect(noiseFilter).connect(noiseGain).connect(this.ambientGain);
    noise.start();
    this.ambientSources.push(noise);
  }

  dispose(): void {
    for (const source of this.ambientSources) {
      try {
        if ("stop" in source && typeof (source as OscillatorNode).stop === "function") (source as OscillatorNode).stop();
        source.disconnect();
      } catch {
        // already stopped
      }
    }
    this.ambientSources = [];
    this.ambientGain?.disconnect();
    this.ambientGain = null;
    this.master?.disconnect();
    this.master = null;
    if (this.ctx) void this.ctx.close();
    this.ctx = null;
  }
}
