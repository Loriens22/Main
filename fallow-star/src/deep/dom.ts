export type Kid = Node | string | null | undefined | false;
/** one element: name, classes, what is in it, what it does */
export const h = (t: string, c = '', k: Kid | Kid[] = [], p: Record<string, any> = {}): HTMLElement => { const e = document.createElement(t); if (c) e.className = c; for (const x of Array.isArray(k) ? k : [k]) if (x) e.append(x as any); for (const [a, v] of Object.entries(p)) a.startsWith('on') || a in e ? (e as any)[a] = v : e.setAttribute(a, v); return e; };
