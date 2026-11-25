package test;

import code.FibonacciHeap;
import code.HeapPerformanceTest;
import code.LeftistHeap;
import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * WS4 (RQ1 trên DevBench): mỗi ca UT do công cụ BA tạo sinh thành đúng một phương thức JUnit.
 * Nguồn đặc tả: results/DevBench/masterba/java_heap/json/test_ut/DOC-TEST_UT-0001.v1.json
 * (commit e812718, đã gộp vào main).
 *
 * Quy ước ánh xạ (xem work/WS4-hao/junit/java_heap/ghi_chu.csv):
 * - "Leftist Tree" = code.LeftistHeap; insertion = insert, traversal = in_order, melding = merge.
 *   Các thao tác này đổi heap tại chỗ (void): "returned tree" = chính heap sau thao tác.
 * - "Fibonacci Heap" = code.FibonacciHeap; insertion = insert, minimum lookup = findMin,
 *   minimum deletion = deleteMin, melding = meld. Code không có phép duyệt phần tử: tập phần tử
 *   được đọc bằng cách lấy hết qua findMin/deleteMin trên heap đó (drain).
 * - "processing step" (DD item.2, item.4): code không có bước nhận yêu cầu riêng, gọi thẳng thao tác.
 * - Ca cần thành phần mà code không có (kho bản ghi, kiểm tra ràng buộc, công cụ phân tích,
 *   so sánh khả năng, test double cho bước nạp phần tử): giữ phương thức mang test_id,
 *   đánh @Disabled kèm lý do, parse_rq1.py tính là không biên dịch được (muc_anh_xa = khong_anh_xa).
 * Giá trị kỳ vọng lấy nguyên từ đặc tả, không sửa cho khớp code.
 */
public class Ws4UtJavaHeapTest {

    // ---- Tiện ích ----

    private static LeftistHeap leftist(int... keys) {
        LeftistHeap h = new LeftistHeap();
        for (int k : keys) {
            h.insert(k);
        }
        return h;
    }

    private static FibonacciHeap fibonacci(int... keys) {
        FibonacciHeap h = new FibonacciHeap();
        for (int k : keys) {
            h.insert(k);
        }
        return h;
    }

    private static List<Integer> sorted(List<Integer> xs) {
        List<Integer> out = new ArrayList<Integer>(xs);
        Collections.sort(out);
        return out;
    }

    private static List<Integer> list(Integer... xs) {
        return new ArrayList<Integer>(Arrays.asList(xs));
    }

    /** Phần tử của Fibonacci Heap (đa tập, đã sắp xếp), lấy bằng findMin/deleteMin cho tới khi rỗng. */
    private static List<Integer> drain(FibonacciHeap h) {
        List<Integer> out = new ArrayList<Integer>();
        int guard = h.size() + 1;
        while (!h.empty() && guard-- > 0) {
            out.add(h.findMin().getKey());
            h.deleteMin();
        }
        assertTrue(h.empty(), "heap not empty after draining size() elements");
        Collections.sort(out);
        return out;
    }

    /*
     * Cây Leftist dựng bằng insert 4, 7, 2, 9, 5. Dò tay theo LeftistHeap.merge:
     *          2
     *        /   \
     *       4     5
     *      /     /
     *     7     9
     * Duyệt trái - nút - phải: [7, 4, 2, 9, 5].
     * Lưu ý: Node là private, không dựng được cây có cấu trúc cho trước, nên cấu trúc trên được dò
     * theo chính merge() của code. Kỳ vọng vì vậy không độc lập với code (xem ghi_chu.csv).
     */
    private static final int[] TREE_KEYS = {4, 7, 2, 9, 5};
    private static final List<Integer> TREE_IN_ORDER = Arrays.asList(7, 4, 2, 9, 5);

    private static final String KHONG_ANH_XA = "khong_anh_xa: ";

    // ---- Leftist Tree, module (DD item.1) ----

    @Test
    public void TC_UT_0001() {
        LeftistHeap t = leftist(6, 2, 3);
        int e = 5;
        t.insert(e);
        assertTrue(t.in_order().contains(e), "tree does not contain inserted element");
    }

    @Test
    public void TC_UT_0002() {
        LeftistHeap t = leftist(TREE_KEYS);
        assertEquals(TREE_IN_ORDER, t.in_order());
    }

    @Test
    public void TC_UT_0003() {
        LeftistHeap a = leftist(1, 5, 9);
        LeftistHeap b = leftist(2, 6);
        a.merge(b);
        assertTrue(a.in_order().containsAll(list(1, 5, 9, 2, 6)), "melded tree: " + a.in_order());
    }

    // ---- Leftist Tree, processing step (DD item.2) ----

    @Test
    public void TC_UT_0004() {
        LeftistHeap t = leftist(6, 2, 3);
        int e = 5;
        t.insert(e);
        assertTrue(t.in_order().contains(e), "tree does not contain inserted element");
    }

    @Test
    public void TC_UT_0005() {
        LeftistHeap t = leftist(TREE_KEYS);
        assertEquals(TREE_IN_ORDER, t.in_order());
    }

    @Test
    public void TC_UT_0006() {
        LeftistHeap a = leftist(1, 5, 9);
        LeftistHeap b = leftist(2, 6);
        a.merge(b);
        assertTrue(a.in_order().containsAll(list(1, 5, 9, 2, 6)), "melded tree: " + a.in_order());
    }

    // ---- Fibonacci Heap, module (DD item.3) ----

    @Test
    public void TC_UT_0007() {
        FibonacciHeap h = fibonacci(5, 3, 18);
        int e = 7;
        h.insert(e);
        assertTrue(drain(h).contains(e), "heap does not contain inserted element");
    }

    @Test
    public void TC_UT_0008() {
        FibonacciHeap h = fibonacci(5, 3, 1, 18, 33);
        int m = 1;
        assertNotNull(h.findMin());
        assertEquals(m, h.findMin().getKey());
    }

    @Test
    public void TC_UT_0009() {
        FibonacciHeap h = fibonacci(5, 3, 1, 18, 33);
        h.deleteMin();
        assertEquals(list(3, 5, 18, 33), drain(h));
    }

    @Test
    public void TC_UT_0010() {
        FibonacciHeap h = fibonacci(1, 4, 1, 7);
        h.deleteMin();
        assertEquals(list(1, 4, 7), drain(h));
    }

    @Test
    public void TC_UT_0011() {
        FibonacciHeap a = fibonacci(3, 8);
        FibonacciHeap b = fibonacci(1, 5);
        a.meld(b);
        List<Integer> elems = drain(a);
        assertTrue(elems.containsAll(list(3, 8, 1, 5)), "melded heap: " + elems);
    }

    // ---- Fibonacci Heap, processing step (DD item.4) ----

    @Test
    public void TC_UT_0012() {
        FibonacciHeap h = fibonacci(5, 3, 18);
        int e = 7;
        h.insert(e);
        assertTrue(drain(h).contains(e), "heap does not contain inserted element");
    }

    @Test
    public void TC_UT_0013() {
        FibonacciHeap h = fibonacci(5, 3, 1, 18, 33);
        int m = 1;
        assertNotNull(h.findMin());
        assertEquals(m, h.findMin().getKey());
    }

    @Test
    public void TC_UT_0014() {
        FibonacciHeap h = fibonacci(5, 3, 1, 18, 33);
        h.deleteMin();
        assertEquals(list(3, 5, 18, 33), drain(h));
    }

    @Test
    public void TC_UT_0015() {
        FibonacciHeap h = fibonacci(1, 4, 1, 7);
        h.deleteMin();
        assertEquals(list(1, 4, 7), drain(h));
    }

    @Test
    public void TC_UT_0016() {
        FibonacciHeap a = fibonacci(3, 8);
        FibonacciHeap b = fibonacci(1, 5);
        a.meld(b);
        List<Integer> elems = drain(a);
        assertTrue(elems.containsAll(list(3, 8, 1, 5)), "melded heap: " + elems);
    }

    // ---- Nạp N phần tử (DD item.5, item.6) ----

    @Test
    @Disabled(KHONG_ANH_XA + "HeapPerformanceTest.test() tự tạo heap và phần tử ngẫu nhiên bên trong, "
            + "không nhận test double, không trả cấu trúc đã nạp, không đếm được số lần insert")
    public void TC_UT_0017() {
    }

    @Test
    @Disabled(KHONG_ANH_XA + "HeapPerformanceTest.test() tự tạo heap và phần tử ngẫu nhiên bên trong, "
            + "không nhận test double, không đưa cấu trúc đã nạp cho bước đo, không đếm được số lần insert")
    public void TC_UT_0018() {
    }

    // ---- Ghi thời gian thao tác (DD item.7, item.8) ----

    private static final String[][] FIVE_COMBOS = {
        {"Leftist Heap", "Insertion"},
        {"Leftist Heap", "Merge"},
        {"Fibonacci Heap", "Insertion"},
        {"Fibonacci Heap", "Deletion"},
        {"Fibonacci Heap", "Merge"},
    };

    private static void assertTimesForFiveCombos(Map<String, Long> times) {
        for (String[] c : FIVE_COMBOS) {
            String key = c[0] + " " + c[1] + " Time";
            assertTrue(times.containsKey(key), "no time recorded for " + key + ": " + times.keySet());
            assertNotNull(times.get(key));
            assertTrue(times.get(key) >= 0, "negative time for " + key);
        }
    }

    @Test
    public void TC_UT_0019() {
        HashMap<String, Long> times = new HeapPerformanceTest(100).test();
        assertTimesForFiveCombos(times);
    }

    @Test
    public void TC_UT_0020() {
        HashMap<String, Long> times = new HeapPerformanceTest(100).test();
        assertTimesForFiveCombos(times);
    }

    // ---- Bản ghi thời gian (DD item.9) ----

    @Test
    @Disabled(KHONG_ANH_XA + "code không có kho bản ghi thời gian (lưu, đọc lại bản ghi)")
    public void TC_UT_0021() {
    }

    @Test
    @Disabled(KHONG_ANH_XA + "code không có kho bản ghi và kiểm tra ràng buộc bản ghi")
    public void TC_UT_0022() {
    }

    @Test
    @Disabled(KHONG_ANH_XA + "code không có kho bản ghi và kiểm tra ràng buộc bản ghi")
    public void TC_UT_0023() {
    }

    @Test
    @Disabled(KHONG_ANH_XA + "code không có kho bản ghi và kiểm tra ràng buộc bản ghi")
    public void TC_UT_0024() {
    }

    // ---- So sánh hiệu năng (DD item.10, item.11) ----

    @Test
    @Disabled(KHONG_ANH_XA + "code không có module so sánh hiệu năng và công cụ phân tích")
    public void TC_UT_0025() {
    }

    @Test
    @Disabled(KHONG_ANH_XA + "code không có module so sánh hiệu năng và công cụ phân tích")
    public void TC_UT_0026() {
    }

    @Test
    @Disabled(KHONG_ANH_XA + "code không có module so sánh hiệu năng và công cụ phân tích")
    public void TC_UT_0027() {
    }

    @Test
    @Disabled(KHONG_ANH_XA + "code không có module so sánh hiệu năng và công cụ phân tích")
    public void TC_UT_0028() {
    }

    // ---- So sánh khả năng (DD item.12, item.13) ----

    @Test
    @Disabled(KHONG_ANH_XA + "code không có module mô tả và so sánh khả năng thao tác")
    public void TC_UT_0029() {
    }

    @Test
    @Disabled(KHONG_ANH_XA + "code không có module mô tả và so sánh khả năng thao tác")
    public void TC_UT_0030() {
    }

    // ---- Khả năng mở rộng (DD item.20, item.21) ----

    private static final int[] SIZES = {10, 100, 1000};

    private static void assertBothStructuresAcrossSizes() {
        for (int n : SIZES) {
            Map<String, Long> times = new HeapPerformanceTest(n).test();
            boolean leftist = false;
            boolean fib = false;
            for (String k : times.keySet()) {
                leftist |= k.startsWith("Leftist Heap");
                fib |= k.startsWith("Fibonacci Heap");
            }
            assertFalse(times.isEmpty(), "no results for size " + n);
            assertTrue(leftist, "no Leftist Tree result for size " + n);
            assertTrue(fib, "no Fibonacci Heap result for size " + n);
        }
    }

    @Test
    public void TC_UT_0031() {
        assertBothStructuresAcrossSizes();
    }

    @Test
    public void TC_UT_0032() {
        assertBothStructuresAcrossSizes();
    }
}
