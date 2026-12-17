// pc-cleanup: READ-ONLY full size map of a drive (copy of the 2026-12-11 scan.cs used for the C: deep scan).
// Writes dirs.tsv (the 4000 biggest folders, depth 6, bytes<TAB>path), bigfiles.tsv (files over 300 MB) and meta.txt.
// Used by scan-tree.ps1. Never deletes anything.
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;

public static class Scan
{
    static Dictionary<string, long> dirSize = new Dictionary<string, long>(StringComparer.OrdinalIgnoreCase);
    static List<KeyValuePair<string, long>> big = new List<KeyValuePair<string, long>>();
    static long denied = 0, files = 0;
    const int MaxDepth = 6;
    const long BigFile = 300L * 1024 * 1024;

    public static void Run(string root, string outDir)
    {
        Walk(root, 0, new List<string>());
        Directory.CreateDirectory(outDir);
        File.WriteAllLines(Path.Combine(outDir, "dirs.tsv"),
            dirSize.OrderByDescending(k => k.Value).Take(4000).Select(k => k.Value + "\t" + k.Key));
        File.WriteAllLines(Path.Combine(outDir, "bigfiles.tsv"),
            big.OrderByDescending(k => k.Value).Take(400).Select(k => k.Value + "\t" + k.Key));
        File.WriteAllText(Path.Combine(outDir, "meta.txt"), "files=" + files + " denied=" + denied);
    }

    static long Walk(string dir, int depth, List<string> chain)
    {
        long total = 0;
        try
        {
            foreach (var f in new DirectoryInfo(dir).EnumerateFiles())
            {
                long len = 0;
                try { len = f.Length; } catch { }
                total += len; files++;
                if (len >= BigFile) lock (big) big.Add(new KeyValuePair<string, long>(f.FullName, len));
            }
        }
        catch { denied++; }
        try
        {
            foreach (var d in new DirectoryInfo(dir).EnumerateDirectories())
            {
                try { if ((d.Attributes & FileAttributes.ReparsePoint) != 0) continue; } catch { continue; }
                total += Walk(d.FullName, depth + 1, chain);
            }
        }
        catch { denied++; }
        if (depth <= MaxDepth) dirSize[dir] = total;
        return total;
    }
}
