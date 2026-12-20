from collections import Counter
import math


# Input: [70, 80, 90]
# Output: 80
def calculate_mean(scores: list) -> float:
    """Öğrencilerin notlarının ortalamasını hesapla."""
    if not scores:
        raise ValueError("Not listesi boş olamaz.")
    return sum(scores) / len(scores)


# Input: [70, 80, 90, 100]
# Output: 85.0
def calculate_median(scores: list) -> float:
    """Öğrencilerin notlarının medyanını hesapla."""
    if not scores:
        raise ValueError("Not listesi boş olamaz.")
    sorted_scores = sorted(scores)
    n = len(sorted_scores)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_scores[mid - 1] + sorted_scores[mid]) / 2.0
    return float(sorted_scores[mid])


# Input: [70, 70, 80, 90]
# Output: 70
def calculate_mode(scores: list) -> int:
    """En sık görülen notu hesapla (mode)."""
    if not scores:
        raise ValueError("Not listesi boş olamaz.")
    counts = Counter(scores)
    return counts.most_common(1)[0][0]


# Input: [10, 20, 30]
# Output: 8.16
def calculate_std(scores: list) -> float:
    """Standart sapmayı hesapla."""
    if not scores:
        raise ValueError("Not listesi boş olamaz.")
    mean = calculate_mean(scores)
    variance = sum((x - mean) ** 2 for x in scores) / len(scores)
    return round(math.sqrt(variance), 2)


# Input: [10, 10, 10, 80] ise output median olmalı
# Input: [1,1,1,1] ise output mode
# Input: [10,15,20,25] ise output mean olmalı.
def determine_best_statistic(data: list) -> str:
    """Veri kümesine göre en uygun merkezi eğilim ölçüsünü seç ('mean', 'median' ya da 'mode')."""
    if not data:
        raise ValueError("Veri listesi boş olamaz.")

    # 1. Tüm değerler özdeşse dağılımda varyasyon yoktur; en uygun ölçü moddur.
    if len(set(data)) == 1:
        return "mode"

    mean = calculate_mean(data)
    median = calculate_median(data)
    q1, _, q3 = calculate_quartiles(data)
    iqr = q3 - q1
    outliers = find_outliers(data)

    # 2. Aykırı değer varsa ve merkezi eğilimi bozuyorsa medyan tercih edilir.
    if outliers and (iqr > 0 or mean != median):
        return "median"

    # 3. Aykırı değer yokken tek bir değer verinin yarısından fazlasını kaplıyorsa mod seçilir.
    most_common_count = Counter(data).most_common(1)[0][1]
    if most_common_count / len(data) > 0.5:
        return "mode"

    # 4. Aykırı değer olmasa da belirgin çarpıklık varsa (Pearson 2. çarpıklık katsayısı > 1) medyan kullanılır.
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    raw_std = math.sqrt(variance)
    if raw_std > 0 and abs(3 * (mean - median) / raw_std) > 1.0:
        return "median"

    # 5. Aykırı değersiz, baskın tekrarı olmayan dengeli dağılımlarda ortalama kullanılır.
    return "mean"


# Input: ([10, 20, 30, 40, 50], 50)
# Output: 30
def calculate_percentile(scores: list, percentile: float) -> float:
    """Belirli bir persentil değerini hesapla (örn. 90. persentil)."""
    if not scores:
        raise ValueError("Not listesi boş olamaz.")
    if not (0 <= percentile <= 100):
        raise ValueError("Persentil değeri 0 ile 100 arasında olmalıdır.")

    sorted_scores = sorted(scores)
    k = (len(sorted_scores) - 1) * (percentile / 100.0)
    f = math.floor(k)
    c = math.ceil(k)

    if f == c:
        return float(sorted_scores[int(k)])
    return float(sorted_scores[f] + (k - f) * (sorted_scores[c] - sorted_scores[f]))


# Input: ([10, 20, 30, 40, 50])
# Output: (20.0, 30.0, 40.0)
def calculate_quartiles(scores: list) -> tuple:
    """Q1, Q2, Q3 çeyrek değerlerini hesapla."""
    q1 = calculate_percentile(scores, 25)
    q2 = calculate_percentile(scores, 50)
    q3 = calculate_percentile(scores, 75)
    return (q1, q2, q3)


# Input: [10, 12, 14, 100]
# Output: [100]
def find_outliers(scores: list) -> list:
    """IQR kullanarak aykırı değerleri tespit et."""
    if not scores:
        raise ValueError("Not listesi boş olamaz.")
    q1, _, q3 = calculate_quartiles(scores)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return [x for x in scores if x < lower or x > upper]


# Input:
#     data = {
#         'Gryffindor': [80, 85, 90],
#         'Slytherin': [60, 65, 70]
#     }
# Output:
#     {
#         'Gryffindor': 85.0,
#         'Slytherin': 65.0
#     }
def house_score_summary(house_scores: dict) -> dict:
    """Her bir grup (Gryffindor, Slytherin vb.) için ortalama ve medyan notları döndür."""
    return {
        house: {
            "mean": calculate_mean(scores),
            "median": calculate_median(scores),
        }
        for house, scores in house_scores.items()
    }


# Input:
#     data = {
#         'Gryffindor': [80, 85, 90],
#         'Slytherin': [60, 65, 70]
#     }
# Output: 'Gryffindor'
def find_top_house(house_scores: dict) -> str:
    """En yüksek ortalamaya sahip grubu döndür."""
    if not house_scores:
        raise ValueError("Ev puanları sözlüğü boş olamaz.")
    return max(house_scores, key=lambda house: calculate_mean(house_scores[house]))
