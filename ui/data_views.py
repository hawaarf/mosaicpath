"""Short, sourced data blocks embedded in the reading guide."""

from html import escape

from catalog import records
from ui.layout import external

STATUS = {
    "estimate": "Estimasi",
    "forecast": "Proyeksi",
    "historical": "Historis",
    "survey": "Survei",
    "survey_expectation": "Ekspektasi responden",
}


def metric_value(metric):
    value = f"{metric['value']:,}".translate(str.maketrans({",": ".", ".": ","}))
    unit = metric["unit"]
    if unit == "%":
        return f"{value}%"
    if unit == "US$ miliar":
        return f"US${value} miliar"
    return f"{value} {unit}"


def metric_cards(metrics, entries):
    cards = []
    for metric_id, title, publisher in entries:
        metric = metrics[metric_id]
        value = metric_value(metric)
        if metric_id == "m08":
            value = f"≈ {value}"
        meta = " · ".join((metric["geography"], metric["period"], STATUS[metric["status"]]))
        cards.append(
            f'<div class="mp-data-card"><strong class="mp-data-value">{escape(value)}</strong>'
            f'<p>{escape(title)}</p><span class="mp-data-meta">{escape(meta)}</span>'
            f'{external(metric["source_id"], publisher)}</div>'
        )
    return f'<div class="mp-data-cards">{"".join(cards)}</div>'


def comparison(metrics, metric_ids, title):
    rows = [metrics[metric_id] for metric_id in metric_ids]
    maximum = max(row["value"] for row in rows)
    bars = []
    for row in rows:
        width = row["value"] / maximum * 100
        status = row["status"]
        bars.append(
            f'<div class="mp-chart-row"><div class="mp-chart-caption">'
            f'<span>{escape(row["period"])} · {STATUS[status]}</span>'
            f'<strong>{escape(metric_value(row))}</strong></div>'
            f'<div class="mp-chart-track" aria-hidden="true"><span class="mp-chart-fill mp-chart-{status}" '
            f'style="width: {width:.2f}%"></span></div></div>'
        )
    return f'<div class="mp-chart"><h4>{escape(title)}</h4>{"".join(bars)}</div>'


def chapter_data():
    metrics = {row["id"]: row for row in records("metrics")}
    digital = metric_cards(metrics, (
        ("m06", "Penduduk Indonesia yang terhubung ke internet.", "APJII via Indonesia Baik"),
        ("m01", "Pemberi kerja responden di Indonesia yang memperkirakan digitalisasi berdampak pada organisasi mereka.", "World Economic Forum"),
        ("m08", "Estimasi nilai transaksi bruto (GMV) ekonomi digital Indonesia.", "Google, Temasek, Bain"),
    ))
    skills = metric_cards(metrics, (
        ("m03", "Pemberi kerja responden yang menilai berpikir analitis sebagai keterampilan inti.", "World Economic Forum"),
        ("m04", "Porsi rata-rata keterampilan pekerja yang diperkirakan berubah atau menjadi usang.", "World Economic Forum"),
    ))
    revenue = comparison(metrics, ("m20", "m21"), "Pendapatan video OTT")
    subscriptions = comparison(metrics, ("m22", "m23"), "Jumlah langganan OTT")
    market_source = external(metrics["m20"]["source_id"], "PwC Indonesia")
    return {
        "dua-jalur": f'''
          <div class="mp-data" data-mp-reveal>
            <h3>Seberapa digital Indonesia?</h3>
            <p class="mp-data-intro">Akses internet dan aktivitas ekonomi digital memberi konteks kenapa dua jalur ini relevan.</p>
            {digital}
          </div>
        ''',
        "cara-kerja": f'''
          <div class="mp-data" data-mp-reveal>
            <h3>Pasar streaming di Indonesia</h3>
            <p class="mp-data-intro">Perkiraan pasar membantu tim produk melihat potensi pertumbuhan dan menentukan apa yang perlu diteliti lebih lanjut.</p>
            <div class="mp-market-grid">{revenue}{subscriptions}</div>
            <p class="mp-chart-note">Satu orang bisa punya beberapa langganan. Sumber · {market_source}</p>
          </div>
        ''',
        "pilihan-karier": f'''
          <div class="mp-data" data-mp-reveal>
            <h3>Kenapa mulai dari kemampuan analisis?</h3>
            <p class="mp-data-intro">Survei global WEF memberi gambaran keterampilan yang dicari perusahaan dan perubahan yang mereka antisipasi.</p>
            {skills}
          </div>
        ''',
    }
