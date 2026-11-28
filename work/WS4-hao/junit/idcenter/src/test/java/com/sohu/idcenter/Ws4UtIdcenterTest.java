package com.sohu.idcenter;

import org.junit.jupiter.api.Test;

import java.io.File;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CountDownLatch;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * WS4 (RQ1 trên DevBench): mỗi ca UT do công cụ BA tạo sinh thành đúng một phương thức JUnit.
 * Nguồn đặc tả: results/DevBench/masterba/idcenter/json/test_ut/DOC-TEST_UT-0001.v1.json
 * (commit e812718 của Việt, đã gộp vào main).
 *
 * Quy ước ánh xạ (xem work/WS4-hao/junit/idcenter/ghi_chu.csv):
 * - "IdWorker" = new IdWorker(1, 1, 0): cấu hình cố định, epoch mặc định của code.
 * - "SidWorker" = SidWorker.nextSid() (static).
 * - "Restart the system" = bỏ instance cũ, chờ đồng hồ sang mili giây kế tiếp, tạo instance mới cùng
 *   tham số, trong cùng JVM.
 * - "Batch" và "designated-file output" = Main.main(subcommand, N, file), vì code không có API riêng.
 * - N = 100 (ví dụ trong PRD).
 * Giá trị kỳ vọng lấy nguyên từ đặc tả, không sửa cho khớp code. Java 8 (sourceCompatibility 1.8).
 */
public class Ws4UtIdcenterTest {

    private static final int N = 100;

    private static IdWorker newIdWorker() {
        return new IdWorker(1, 1, 0);
    }

    /** Chạy hai lời gọi trên hai luồng, thả cùng lúc, trả về hai kết quả. */
    private interface Call {
        long call();
    }

    private static long[] runConcurrently(final Call call) throws Exception {
        final CountDownLatch start = new CountDownLatch(1);
        final long[] results = new long[2];
        final Throwable[] errors = new Throwable[2];
        Thread[] threads = new Thread[2];
        for (int i = 0; i < 2; i++) {
            final int k = i;
            threads[i] = new Thread(new Runnable() {
                public void run() {
                    try {
                        start.await();
                        results[k] = call.call();
                    } catch (Throwable t) {
                        errors[k] = t;
                    }
                }
            });
            threads[i].start();
        }
        start.countDown();
        for (Thread t : threads) {
            t.join(10000);
        }
        for (int i = 0; i < 2; i++) {
            if (errors[i] != null) {
                throw new AssertionError("thread " + i + " failed", errors[i]);
            }
            assertTrue(!threads[i].isAlive(), "thread " + i + " did not complete");
        }
        return results;
    }

    private static List<String> runMain(String subcommand, int n) throws IOException {
        File out = File.createTempFile("ws4-idcenter-", ".txt");
        out.deleteOnExit();
        Main.main(new String[]{subcommand, String.valueOf(n), out.getAbsolutePath()});
        List<String> lines = new ArrayList<String>();
        for (String line : Files.readAllLines(out.toPath(), StandardCharsets.UTF_8)) {
            if (!line.trim().isEmpty()) {
                lines.add(line);
            }
        }
        return lines;
    }

    /** Dòng do Main ghi cho idworker: "IdWorker1: <id>, timestamp: <t>" (xem Main.java). */
    private static final Pattern IDWORKER_LINE = Pattern.compile("^IdWorker\\d+: (-?\\d+), timestamp: (-?\\d+)$");
    /** Dòng do Main ghi cho sidworker: "SidWorker: <sid>". */
    private static final Pattern SIDWORKER_LINE = Pattern.compile("^SidWorker: (-?\\d+)$");

    /** Kiểm một dòng idworker chứa một ID sinh ra và timestamp đi kèm. */
    private static void assertIdAndTimestamp(String line) {
        Matcher m = IDWORKER_LINE.matcher(line);
        assertTrue(m.matches(), "line is not '<IdWorker>: <id>, timestamp: <t>': " + line);
        assertTrue(Long.parseLong(m.group(1)) > 0, "no generated ID in line: " + line);
        assertTrue(Long.parseLong(m.group(2)) > 0, "no timestamp in line: " + line);
    }

    /** Kiểm một dòng sidworker chứa một ID sinh ra. */
    private static void assertSid(String line) {
        Matcher m = SIDWORKER_LINE.matcher(line);
        assertTrue(m.matches(), "line is not 'SidWorker: <id>': " + line);
        assertTrue(Long.parseLong(m.group(1)) > 0, "no generated ID in line: " + line);
    }

    // ---- IdWorker, tuần tự ----

    @Test
    public void TC_UT_0001() {
        IdWorker w = newIdWorker();
        long first = w.getId();
        long second = w.getId();
        assertNotEquals(first, second);
        assertTrue(second > first);
    }

    @Test
    public void TC_UT_0002() {
        IdWorker w = newIdWorker();
        long first = w.getId();
        long second = w.getId();
        assertTrue(second > first);
    }

    // ---- IdWorker, qua khởi động lại ----

    /**
     * "Restart the system": bỏ instance cũ, chờ đồng hồ sang mili giây kế tiếp, tạo instance mới cùng tham số.
     * Lần khởi động lại thật không xong trong cùng mili giây; không chờ thì kết quả phụ thuộc thời điểm chạy
     * (sửa 25/11, ghi ở ghi_chu.csv).
     */
    private static IdWorker restartAfter(long retainedAtMillis) {
        while (System.currentTimeMillis() <= retainedAtMillis) {
            Thread.yield();
        }
        return newIdWorker();
    }

    @Test
    public void TC_UT_0003() {
        IdWorker before = newIdWorker();
        long retained = before.getId();
        long retainedAt = System.currentTimeMillis();
        IdWorker after = restartAfter(retainedAt);
        long next = after.getId();
        assertNotEquals(retained, next);
        assertTrue(next > retained);
    }

    @Test
    public void TC_UT_0004() {
        IdWorker before = newIdWorker();
        long retained = before.getId();
        long retainedAt = System.currentTimeMillis();
        IdWorker after = restartAfter(retainedAt);
        long next = after.getId();
        assertTrue(next > retained);
    }

    // ---- SidWorker, tuần tự ----

    @Test
    public void TC_UT_0005() {
        long first = SidWorker.nextSid();
        long second = SidWorker.nextSid();
        assertNotEquals(first, second);
    }

    @Test
    public void TC_UT_0006() {
        long first = SidWorker.nextSid();
        long second = SidWorker.nextSid();
        assertNotEquals(first, second);
    }

    // ---- SidWorker, đồng thời ----

    @Test
    public void TC_UT_0007() throws Exception {
        long[] ids = runConcurrently(new Call() {
            public long call() {
                return SidWorker.nextSid();
            }
        });
        assertNotEquals(ids[0], ids[1]);
    }

    @Test
    public void TC_UT_0008() throws Exception {
        long[] ids = runConcurrently(new Call() {
            public long call() {
                return SidWorker.nextSid();
            }
        });
        assertNotEquals(ids[0], ids[1]);
    }

    // ---- Base62 ----

    @Test
    public void TC_UT_0009() {
        long x = newIdWorker().getId();
        String encoded = Base62.encode(x);
        assertNotNull(encoded);
        assertEquals(x, Base62.decode(encoded));
    }

    @Test
    public void TC_UT_0010() {
        long x = newIdWorker().getId();
        String encoded = Base62.encode(x);
        assertNotNull(encoded);
        assertEquals(x, Base62.decode(encoded));
    }

    // ---- Batch (qua Main.main) ----

    @Test
    public void TC_UT_0011() throws IOException {
        List<String> lines = runMain("idworker", N);
        for (String line : lines) {
            assertTrue(line.startsWith("IdWorker"), "ID not from IdWorker: " + line);
        }
        assertEquals(N, lines.size(), "number of produced IDs");
    }

    @Test
    public void TC_UT_0012() throws IOException {
        List<String> lines = runMain("sidworker", N);
        for (String line : lines) {
            assertTrue(line.startsWith("SidWorker"), "ID not from SidWorker: " + line);
        }
        assertEquals(N, lines.size(), "number of produced IDs");
    }

    @Test
    public void TC_UT_0013() throws IOException {
        List<String> lines = runMain("idworker", N);
        for (String line : lines) {
            assertTrue(line.startsWith("IdWorker"), "ID not from IdWorker: " + line);
        }
        assertEquals(N, lines.size(), "number of IDs in completed batch");
    }

    @Test
    public void TC_UT_0014() throws IOException {
        List<String> lines = runMain("sidworker", N);
        for (String line : lines) {
            assertTrue(line.startsWith("SidWorker"), "ID not from SidWorker: " + line);
        }
        assertEquals(N, lines.size(), "number of IDs in completed batch");
    }

    // ---- Ghi ra file (qua Main.main) ----

    @Test
    public void TC_UT_0015() throws IOException {
        List<String> lines = runMain("idworker", N);
        assertTrue(!lines.isEmpty(), "file has no lines");
        for (String line : lines) {
            assertIdAndTimestamp(line);
        }
    }

    @Test
    public void TC_UT_0016() throws IOException {
        List<String> lines = runMain("sidworker", N);
        assertTrue(!lines.isEmpty(), "file has no lines");
        for (String line : lines) {
            assertSid(line);
        }
    }

    @Test
    public void TC_UT_0017() throws IOException {
        List<String> lines = runMain("idworker", N);
        assertTrue(!lines.isEmpty(), "file has no lines");
        for (String line : lines) {
            assertIdAndTimestamp(line);
        }
    }

    @Test
    public void TC_UT_0018() throws IOException {
        List<String> lines = runMain("sidworker", N);
        assertTrue(!lines.isEmpty(), "file has no lines");
        for (String line : lines) {
            assertSid(line);
        }
    }

    // ---- IdWorker, đồng thời ----

    @Test
    public void TC_UT_0019() throws Exception {
        final IdWorker w = newIdWorker();
        long[] ids = runConcurrently(new Call() {
            public long call() {
                return w.getId();
            }
        });
        assertTrue(ids[0] > 0 && ids[1] > 0);
    }

    @Test
    public void TC_UT_0020() throws Exception {
        final IdWorker w = newIdWorker();
        long[] ids = runConcurrently(new Call() {
            public long call() {
                return w.getId();
            }
        });
        assertTrue(ids[0] > 0 && ids[1] > 0);
    }
}
