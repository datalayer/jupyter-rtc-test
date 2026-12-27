/**
 * A small seeded generator (mulberry32), the same in TypeScript and in Python
 * (`jupyter_rtc_test/bench/rng.py`): a scenario with a seed issues the same
 * operations in both runtimes.
 */

// ASCII only: a character is one index unit in every library and runtime.
export const ALPHABET = 'abcdefghijklmnopqrstuvwxyz0123456789 \n';

/** The seed of an independent stream (one per client) of a run. */
export function streamSeed(seed: number, stream: number): number {
  return (Math.imul(seed, 0x9e3779b1) + Math.imul(stream, 0x85ebca6b) + 1) >>> 0;
}

export class Rng {
  private state: number;

  constructor(seed: number) {
    this.state = seed >>> 0;
  }

  u32(): number {
    this.state = (this.state + 0x6d2b79f5) >>> 0;
    let t = this.state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return (t ^ (t >>> 14)) >>> 0;
  }

  /** An integer in [0, bound). */
  below(bound: number): number {
    return this.u32() % bound;
  }

  chance(probability: number): boolean {
    return this.u32() < probability * 4294967296;
  }

  text(length: number): string {
    let out = '';
    for (let i = 0; i < length; i++) {
      out += ALPHABET[this.u32() % ALPHABET.length];
    }
    return out;
  }
}
