// A small zip reader for NCERT's whole-book downloads (e.g. iebe1dd.zip): lists the files and inflates them on the
// device with the browser's own DecompressionStream ("deflate-raw"). Reads stored and deflated entries only,
// which is what NCERT's zips use. Nothing leaves the phone.

/** Entries of a zip Blob: [{ name, size, read(): Promise<Blob> }]. */
export async function unzip(blob) {
  const tail = new DataView(await blob.slice(Math.max(0, blob.size - 65557)).arrayBuffer());
  let eocd = -1;
  for (let i = tail.byteLength - 22; i >= 0; i--) if (tail.getUint32(i, true) === 0x06054b50) { eocd = i; break; }
  if (eocd < 0) throw new Error('This is not a zip file');
  let count = tail.getUint16(eocd + 10, true), cdSize = tail.getUint32(eocd + 12, true), cdOff = tail.getUint32(eocd + 16, true);
  if (cdOff === 0xffffffff || count === 0xffff) throw new Error('This zip is too large to open here');
  const cd = new DataView(await blob.slice(cdOff, cdOff + cdSize).arrayBuffer());
  const out = [];
  for (let p = 0, n = 0; n < count && p + 46 <= cd.byteLength; n++) {
    if (cd.getUint32(p, true) !== 0x02014b50) break;
    const method = cd.getUint16(p + 10, true), csize = cd.getUint32(p + 20, true), size = cd.getUint32(p + 24, true);
    const nlen = cd.getUint16(p + 28, true), xlen = cd.getUint16(p + 30, true), clen = cd.getUint16(p + 32, true);
    const local = cd.getUint32(p + 42, true);
    const name = new TextDecoder().decode(new Uint8Array(cd.buffer, cd.byteOffset + p + 46, nlen));
    p += 46 + nlen + xlen + clen;
    if (name.endsWith('/')) continue;
    out.push({
      name, size,
      async read() {
        const h = new DataView(await blob.slice(local, local + 30).arrayBuffer());
        const start = local + 30 + h.getUint16(26, true) + h.getUint16(28, true);
        const raw = blob.slice(start, start + csize);
        if (method === 0) return raw;
        if (method !== 8) throw new Error(`Can't open ${name} (packed in an unusual way)`);
        if (typeof DecompressionStream === 'undefined') throw new Error('This browser is too old to open zip files. Update it, or add the chapter PDFs one by one.');
        return new Response(raw.stream().pipeThrough(new DecompressionStream('deflate-raw'))).blob();
      },
    });
  }
  return out;
}
