# Merge Columns

### Fonksiyonun Temel Amacı

Bu fonksiyonun amacı, Pandas DataFrame içerisinde bulunan birden fazla kolonu birleştirerek yeni bir kolon oluşturmaktır.
Birden fazla kolonun içerisindeki değerler belirtilen `separator` kullanılarak tek bir metin haline getirilir.

Fonksiyon:

- `df` parametresinin Pandas DataFrame olup olmadığını kontrol eder.
- Birleştirilecek kolonların liste şeklinde verilmesini sağlar.
- En az iki kolon seçilip seçilmediğini kontrol eder.
- Birleştirilmek istenen kolonların DataFrame içerisinde bulunup bulunmadığını kontrol eder.
- Yeni kolon isminin geçerli olup olmadığını kontrol eder.
- Aynı isimde bir kolonun daha önce bulunup bulunmadığını kontrol eder.
- `separator` parametresinin string olup olmadığını kontrol eder.
- Seçilen kolonlardaki eksik değerleri boş string ile doldurur.
- Kolonlardaki değerleri string veri tipine dönüştürür.
- Kolonları belirtilen ayraç ile birleştirerek yeni kolonu oluşturur.
- İstenirse orijinal kolonları DataFrame'den kaldırır.
- Yeni DataFrame, oluşturulan kolonun adı ve birleştirilen kolonların listesi olmak üzere üç değer döndürür.

### Fonksiyonun Oluşturulması

    def merge_columns(
            df: pd.DataFrame,
            columns: list[str],
            new_column: str,
            separator: str = " ",
            drop_original: bool = False
    ) -> tuple[pd.DataFrame, str, list[str]]:

Fonksiyon beş adet parametre almaktadır.

`df`, üzerinde işlem yapılacak Pandas DataFrame'dir.

`columns`, birleştirilmek istenen kolonların isimlerini içeren listedir.

`new_column`, birleştirme sonucunda oluşturulacak yeni kolonun ismidir.

`separator`, kolon değerleri birleştirilirken aralarına eklenecek ayraçtır. Varsayılan değeri `" "` yani boşluktur.

`drop_original`, birleştirme işleminden sonra orijinal kolonların DataFrame'den silinip silinmeyeceğini belirler. 
Varsayılan değeri `False` olduğu için orijinal kolonlar varsayılan olarak korunur. Koruma nedeni veri kaybını önlemek içindir.

Fonksiyonun dönüş tipi:

    tuple[pd.DataFrame, str, list[str]]

şeklinde tanımlanmıştır. Bu nedenle fonksiyon üç değer döndürür:

1. İşlem uygulanmış DataFrame
2. Oluşturulan yeni kolonun adı
3. Birleştirilen kolonların listesi

### DataFrame Tip Kontrolü

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "The parameter must be a pandas DataFrame."
        )

Fonksiyonun doğru veri tipiyle çalıştığından emin olmak için `isinstance()` kullanıyoruz.
Burada `df` değişkeninin Pandas DataFrame olup olmadığı kontrol edilir.
Eğer `df` bir DataFrame değilse `TypeError` oluşturulur ve fonksiyon çalışmayı durdurur.
Burada özellikle `not` kullanımına dikkat etmek gerekir.

    if not isinstance(df, pd.DataFrame)

ifadesi "df bir DataFrame değilse şunu yap" anlamına gelir.

Mevcut kodda bunun yerine `if isinstance(df, pd.DataFrame):`
şeklinde bir kontrol bulunuyorsa bu kullanım hatalıdır. "df bir DataFrame ise bunu yap" demiş oluruz.
DataFrame gönderildiğinde fonksiyon doğrudan `return` ederek merge işlemini gerçekleştirmeden sonlanır.

Bu nedenle doğru kullanım `if not isinstance(df, pd.DataFrame):` şeklinde olmalıdır.

### columns Parametresinin Kontrol Edilmesi

    if not isinstance(columns, list):
        raise TypeError("The columns parameter must be a list[str].")

Birleştirilecek kolonların isimleri `columns` parametresi üzerinden alınmaktadır.

Bu nedenle `columns` parametresinin liste olması beklenmektedir çünkü tek bir kolonda birleştirme yapılamamaktadır. Min 2 adet kolon olması gerekir.
Örneğin `columns = ["first_name", "last_name"]` geçerli bir kullanımdır.
Buradaki `list[str]` type hint'i ise listenin string değerlerden oluşmasının beklendiğini belirtir.
Bu kontrol sayesinde fonksiyona bir liste yerine farklı bir veri tipi gönderilmesi engellenir.

### En Az İki Kolon Kontrolü

    if len(columns) < 2:
        raise ValueError(
            "At least two columns must be selected to merge columns."
        )

Fonksiyonun amacı birden fazla kolonu birleştirmek olduğu için en az iki kolon seçilmesi gerekir.
Burada `len()` fonksiyonu kullanılarak `columns` listesinin uzunluğu kontrol edilir.

Hızlıca bakmak istersek

    ["first_name", "last_name"]

listesinin uzunluğu `2` olduğu için kontrol başarılıdır. Ancak

    ["first_name"]

gibi yalnızca bir kolon gönderilirse fonksiyon `ValueError` oluşturur.
Bu kontrol sayesinde fonksiyonun amacına uygun olmayan bir kullanım engellenmiş olur.

---

### Mevcut Kolonların Kontrol Edilmesi

    missing_columns = []

    for col in columns:

        if col not in df.columns:
            missing_columns.append(col)

Birleştirilmek istenen kolonların DataFrame içerisinde gerçekten bulunup bulunmadığı kontrol edilir.

Öncelikle bulunamayan kolonları saklamak için `missing_columns = []` şeklinde boş bir liste oluşturulur.
Daha sonra `columns` listesindeki her kolon `for` döngüsü ile tek tek kontrol edilir.

    for col in columns:

Burada `col`, her döngüde `columns` listesindeki bir kolon ismini temsil eder.

    if col not in df.columns:

ifadesi ise bu kolonun DataFrame içerisinde bulunup bulunmadığını kontrol eder. in -> içinde mi

Eğer kolon bulunmuyorsa:

    missing_columns.append(col)

ile kolon `missing_columns` listesine eklenir.

Daha sonra:

    if missing_columns:
        raise ValueError(
            f"The following column(s) are missing: {', '.join(missing_columns)}"
        )

ile eksik kolonların tamamı kullanıcıya bildirilir.
Burada eksik kolonları tek tek hata vererek durdurmak yerine önce tamamını tespit etmek daha kullanışlıdır. Böylece birden fazla hatalı kolon varsa hepsini aynı anda görülebilir.

### new_column Parametresinin Kontrol Edilmesi

    if not isinstance(new_column, str):
        raise TypeError("The new_column parameter must be a text string.")

Yeni oluşturulacak kolonun ismi `new_column` parametresi ile belirlenmektedir.
Kolon isimleri string olması gerektiğinden burada veri tipi kontrolü yapılır.

### Yeni Kolon İsminin Boş Olmasının Engellenmesi

    if new_column.strip() == "":
        raise ValueError("The new column name cannot be empty.")

Yeni kolon isminin boş bir string olmasına izin verilmez. oluşturulacak kolona isim verilmesi zorunludur.
Burada `strip()` metodu kullanılmaktadır. `strip()` string değerinin başındaki ve sonundaki boşlukları temizleyerek kontrol yapılmasını sağlar.

### Aynı İsimde Kolon Kontrolü

    if new_column in df.columns:
        raise ValueError(
            f"A column named '{new_column}' already exists."
        )

Yeni oluşturulacak kolonun ismi DataFrame içerisinde daha önceden bulunuyorsa işlem durdurulur.
Örneğin DataFrame içerisinde zaten:

    full_name

isimli bir kolon varsa ve:

    new_column = "full_name"

şeklinde yeni kolon oluşturulmaya çalışılırsa `ValueError` oluşturulur.
Bu kontrolün amacı mevcut bir kolonun üzerine yanlışlıkla yeni bir işlem yapılmasını engellemektir.
Mümkün olduğunca verilerin korunması hedeflenmektedir.

### separator Parametresinin Kontrol Edilmesi

    if not isinstance(separator, str):
        raise TypeError("The separator parameter must be a string.")

`separator`, birleştirilecek kolonların arasına yerleştirilecek karakter veya karakter grubunu temsil eder.

Varsayılan değeri:

    separator = " "

şeklindedir.

Bu nedenle:

    first_name + " " + last_name

mantığıyla birleştirme yapılabilir.

Farklı bir separator da kullanılabilir.

Örneğin:

    separator = "-"

verildiğinde değerler arasında `-` karakteri kullanılır.
Separator'ın string olması gerektiği için burada da `isinstance()` ile tip kontrolü yapılmaktadır.

### Kolonların Birleştirilmesi

Fonksiyonun asıl veri temizleme işlemi aşağıdaki kod bloğunda gerçekleştirilir:

    df[new_column] = (
        df[columns]
        .fillna("")
        .astype(str)
        .agg(separator.join, axis=1)
        .str.strip()
    )

Bu kod birden fazla Pandas işleminin zincir halinde kullanıldığı önemli bir bölümdür.

İlk olarak:

    df[columns]

ifadesi ile yalnızca birleştirilmek istenen kolonlar DataFrame içerisinden seçilir.

Örneğin:

    columns = ["first_name", "last_name"]

ise yalnızca bu iki kolon üzerinde işlem yapılır.

### Eksik Değerlerin Doldurulması

    .fillna("")

`fillna()` metodu eksik yani `NaN` değerleri belirlenen değer ile değiştirmek için kullanılır.

Burada:

    .fillna("")

kullanıldığı için eksik değerler boş string ile değiştirilir.
Bunun temel amacı, birleştirme sırasında `NaN` değerlerinin metin olarak sonuçta görünmesini engellemektir.
Örneğin eksik bir değer:

    NaN

yerine:

    ""

haline getirilir.

### Değerlerin String'e Dönüştürülmesi

    .astype(str)

Bu aşamada seçilen kolonlardaki değerler string veri tipine dönüştürülür.
Bunun nedeni `separator.join()` metodunun string değerler ile çalışmasıdır.

Örneğin sayısal bir değer:

    25

string'e dönüştürüldüğünde:

    "25"

haline gelir. Böylece farklı veri tiplerine sahip kolonların da tek bir string içerisinde birleştirilmesi mümkün olur.

### Kolonların Satır Bazında Birleştirilmesi

    .agg(separator.join, axis=1)

Birleştirme işleminin gerçekleştiği temel bölüm burasıdır.
Burada `agg()` metodu kullanılarak her satırdaki kolon değerleri `separator.join` fonksiyonuna gönderilir.
`axis=1` kullanılması işlemin **satır bazında** yapılacağını belirtir.

Örneğin:

    first_name | last_name
    ----------------------
    Ali        | Yılmaz

şeklindeki bir satır:

    "Ali Yılmaz"

haline gelir.

Buradaki:

    separator.join

ifadesi separator değerini kullanarak stringleri birleştirir.

Separator varsayılan olarak:

    " "

olduğu için değerler arasında boşluk bırakılır.

---

### Baştaki ve Sondaki Boşlukların Temizlenmesi

    .str.strip()

Birleştirme işleminden sonra `.str.strip()` kullanılarak oluşan string değerlerin başındaki ve sonundaki gereksiz boşluklar temizlenir.
Bu özellikle eksik değerler nedeniyle oluşabilecek gereksiz boşlukların olmaması açısından önemlidir.
Örneğin bir satırda yalnızca ilk kolonun değeri varsa sonuç:

    "Ali "

şeklinde oluşabilir.

`.str.strip()` sonrasında:

    "Ali"

haline gelir. Bu sayede oluşturulan yeni kolon daha temiz bir metin yapısına sahip olur.

### Yeni Kolonun Oluşturulması

Tüm işlemler tamamlandıktan sonra:

    df[new_column] = ...

ile elde edilen sonuç DataFrame içerisinde yeni bir kolona atanır.

Örneğin:

    new_column = "full_name"

ise:

    df["full_name"]

şeklinde yeni bir kolon oluşturulur.

Bu kolon, `columns` parametresinde belirtilen kolonların birleştirilmiş halini içerir.

### Orijinal Kolonların Silinmesi

    if drop_original:
        df = df.drop(columns=columns)

`drop_original` parametresi `True` olarak verilmişse birleştirme işleminde kullanılan orijinal kolonlar DataFrame'den kaldırılır.
Burada `if drop_original:` ifadesi boolean değerin kontrolünü yapmaktadır.

Varsayılan değer:

    drop_original = False

olduğu için kullanıcı özellikle `True` göndermediği sürece orijinal kolonlar korunur.

Örneğin:

    drop_original=True

kullanıldığında `first_name` ve `last_name` kolonları kaldırılır ve bunların yerine oluşturulan `full_name` kolonu kullanılır.
Bu özellik özellikle veri setinde gereksiz kolonları azaltmak ve daha sade bir DataFrame oluşturmak istediğimiz durumlarda kullanışlıdır. 
Varsayılan değerin False olması veri kaybını veya hatalı işlemi engellemek içindir.

---

### Fonksiyonun Çıktısı

    return df, new_column, columns

Fonksiyon üç değer döndürmektedir.

İlk değer `df` işlem uygulanmış DataFrame'dir.

İkinci değer `new_column` oluşturulan yeni kolonun ismidir.

Üçüncü değer `columns` birleştirme işleminde kullanılan orijinal kolonların listesidir.

Örneğin:

    columns = ["first_name", "last_name"]

ve:

    new_column = "full_name"

ise fonksiyonun ikinci ve üçüncü çıktıları:

    "full_name"

ve:

    ["first_name", "last_name"]

olacaktır.

Bu sayede yalnızca işlem sonucundaki DataFrame değil, yapılan işlemin hangi kolonlar üzerinden gerçekleştirildiği de fonksiyon çıktısında takip edilebilir. 
Fonksiyonun kullanımında çıktı olarak loglarda yapılan işlem görülebilmektedir. 

---

## Kullanım Örneği

Fonksiyonu kullanmak için Pandas DataFrame oluşturduktan sonra birleştirilecek kolonları liste halinde belirleyebiliriz.

    import pandas as pd

    from merge_columns import merge_columns

    df = pd.DataFrame({
        "first_name": ["Ali", "Ayşe", "Mehmet"],
        "last_name": ["Yılmaz", "Kaya", "Demir"]
    })

    merged_df, new_column, original_columns = merge_columns(
        df,
        ["first_name", "last_name"],
        "full_name"
    )

    print(merged_df)

Bu işlem sonucunda `first_name` ve `last_name` kolonları birleştirilerek:

    full_name

isimli yeni bir kolon oluşturulur.

Varsayılan `separator=" "` olduğu için değerler arasında boşluk bulunur.

Fonksiyonun döndürdüğü:

    merged_df

birleştirme işlemi uygulanmış DataFrame'i,

    new_column

oluşturulan kolonun adını,

    original_columns

ise birleştirme işleminde kullanılan kolonların listesini temsil eder.

Orijinal kolonların da kaldırılması istenirse:

    drop_original=True

parametresi kullanılabilir.

---

## Kısaca Fonksiyonun Çalışma Akışı

Fonksiyonun tamamını mantıksal olarak özetlemek istediğimiz de parametre olarak alınan 
kolon isimleri DataFrame üzerinde bulunarak birleştirme merge işlemi yapılır. Belirtilen True False değerine göre
birleştirme yapılan kolonlar silinebilir veya DataFrame üzerinde kalabilir. 
