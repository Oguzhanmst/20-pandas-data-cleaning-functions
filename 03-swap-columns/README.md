# Swap Columns

### Fonksiyonun Temel Amacı

Bu fonksiyonun amacı, Pandas DataFrame içerisinde bulunan iki kolonun yerlerini değiştirmektir.

Fonksiyon:

- Pandas DataFrame kontrolü yapar.
- `first_column` parametresinin string olup olmadığını kontrol eder.
- `second_column` parametresinin string olup olmadığını kontrol eder.
- Değiştirilmek istenen kolonların DataFrame içerisinde bulunup bulunmadığını kontrol eder.
- Aynı kolonun iki farklı parametreye verilmesini engeller.
- Kolonların DataFrame içerisindeki index değerlerini bulur.
- İki kolonun mevcut sıralamasını değiştirir.
- Yeni kolon sıralamasını DataFrame'e uygular.
- Değiştirilmiş DataFrame ile birlikte hangi iki kolonun değiştirildiğini döndürür.

### Fonksiyonun Oluşturulması

    def swap_columns(
            df: pd.DataFrame,
            first_column: str,
            second_column: str
    ) -> tuple[pd.DataFrame, tuple[str, str]]:

Fonksiyon üç adet parametre almaktadır.

İlk parametre `df`, üzerinde işlem yapılacak Pandas DataFrame'dir.

İkinci parametre `first_column`, yeri değiştirilecek ilk kolonun ismidir.

Üçüncü parametre `second_column`, yeri değiştirilecek ikinci kolonun ismidir.

Fonksiyonun dönüş tipi `tuple[pd.DataFrame, tuple[str, str]]` olarak tanımlanmıştır.

Yani fonksiyon iki değer döndürür:

1. Kolonları değiştirilmiş DataFrame
2. Değiştirilen kolon isimlerini içeren tuple

### DataFrame Tip Kontrolü

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "The parameter must be a pandas DataFrame."
        )

Fonksiyonun doğru veri tipiyle çalıştığından emin olmak için `isinstance()` kullanıyoruz.
`isinstance(df, pd.DataFrame)` ifadesi `df` değişkeninin Pandas DataFrame olup olmadığını kontrol eder.
Bu kontrol sayesinde fonksiyonun DataFrame olmayan bir veri üzerinde çalıştırılması engellenir.

### first_column ve second_column Parametrelerinin Kontrol Edilmesi

    if not isinstance(first_column, str):
        raise TypeError(
            "The first_column parameter must be a string value."
        )

`first_column` parametresi kolon ismini temsil ettiği için string olması gerekir.
Buradaki kontrolün amacı, fonksiyona beklenmeyen bir veri tipi gönderilmesini engellemektir.

    if not isinstance(second_column, str):
        raise TypeError(
            "The second_column parameter must be a string value."
        )

Aynı kontrol `second_column` için de yapılmaktadır. Bu parametrenin de string olması gerekir.

### Mevcut Kolonların Kontrol Edilmesi

Fonksiyonun bir sonraki adımında değiştirilecek kolonların data içerisinde gerçekten bulunup bulunmadığı kontrol edilir.
Olmayan bir kolon adı verilmesi durumunda hata olacaktır bu durumun önün geçilmesi adına yapılmaktadır. 

    missing_columns = []

Burada bulunamayan kolon isimlerini saklamak için boş bir liste oluşturuyoruz. Daha sonra ilk kolon kontrol edilir:

    if first_column not in df.columns:
        missing_columns.append(first_column)

`df.columns`, DataFrame içerisinde bulunan kolon isimlerini temsil eder. Gönderilen parametre yani kolon adı data içeriside yoksa `missing_columns` içine eklenir. 
Aynı kontrol ikinci kolon için de yapılır

    if second_column not in df.columns:
        missing_columns.append(second_column)

Bu şekilde hem `first_column` hem de `second_column` kontrol edilmiş olur.

### Eksik Kolonların Hata Olarak Bildirilmesi

    if missing_columns:
        raise ValueError(
            f"The following column(s) are missing: "
            f"{', '.join(missing_columns)}"
        )

Eğer `missing_columns` listesinin içerisinde herhangi bir değer varsa fonksiyon `ValueError` oluşturur. Buradda aslında kontrol ettiğimiz işlem missing_columns var mı yani içi dolu mu demek istiyoruz.
Burada yalnızca işlemin başarısız olduğu belirtilmez. Eksik olan kolonun ismi de hata mesajında gösterilir.
Bu yaklaşım özellikle birden fazla kolonla işlem yapan fonksiyonlarda hata ayıklamayı kolaylaştırır.

### Aynı Kolonun Seçilmesinin Engellenmesi

Fonksiyonun bir diğer kontrolü, aynı kolonun hem `first_column` hem de `second_column` olarak seçilmesini engellemektir.

    if first_column == second_column:
        raise ValueError(
            "Two different selections must be made to change the column."
        )

Örneğin:

    first_column = "name"
    second_column = "name"

şeklinde bir kullanım yapılırsa iki parametre de aynı kolonu göstermektedir.
Aslında burada yapılacak bir kolon değişimi olmadığı için hata veya gereksiz işlem yükü olabilir.
Bir kolonun kendisiyle yer değiştirmesinin herhangi bir anlamı olmadığı için fonksiyon bunu geçersiz bir kullanım olarak kabul eder ve `ValueError` oluşturur.
Bu kontrol sayesinde fonksiyonun yalnızca iki farklı kolon arasında yer değiştirme yapması sağlanır.

### Kolonların Liste Haline Getirilmesi

Kontroller başarılı olduktan sonra DataFrame'in mevcut kolon sıralamasını bir listeye aktarıyoruz.

    columns = list(df.columns)

Örneğin DataFrame'in kolonları:

    name
    age
    city
    email

ise:

    columns

değişkeni:

    ["name", "age", "city", "email"]

şeklinde bir liste olacaktır.

Burada `list()` kullanmamızın nedeni kolon sıralaması üzerinde değişiklik yapabilmektir. Bu listenin içerisindeki iki elemanın yerini değiştireceğiz.

Örneğin:

    ["name", "age", "city", "email"]

listesinde `name` ve `email` kolonlarının yerini değiştirmek istiyoruz.

Sonuç:

    ["email", "age", "city", "name"]

olmalıdır.

Bu işlemi gerçekleştirebilmek için önce kolonların listedeki konumlarını bulmamız gerekir bunun için index değerlerini alırız.

### Kolonların Index Değerlerinin Bulunması

İlk kolonun index değeri `first_index = columns.index(first_column)` ile bulunur. Aynı durum ikinci kolon içinde geçerlidir.

Burada Python listelerinin `.index()` metodundan faydalanıyoruz.

### Kolonların Yerlerinin Değiştirilmesi

Fonksiyonun asıl kolon değiştirme işlemi burada gerçekleştirilir:

    columns[first_index], columns[second_index] = (
        columns[second_index],
        columns[first_index]
    )

Bu yapı Python'da **tuple unpacking** kullanılarak iki değerin aynı anda değiştirilmesini sağlar. Detaylı açıklamak gerekirse

Örneğin elimizde:

    columns = ["name", "age", "city", "email"]

olduğunu düşünelim.

Ve:

    first_index = 0
    second_index = 3

olsun.

Bu durumda:

    columns[first_index]

ifadesi:

    "name"

değerini,

    columns[second_index]

ifadesi ise:

    "email"

değerini temsil eder.

Kod:

    columns[first_index], columns[second_index] = (
        columns[second_index],
        columns[first_index]
    )

şeklinde çalıştığında:

    columns[0] = "email"
    columns[3] = "name"

olur.

Sonuç olarak liste:

    ["email", "age", "city", "name"]

haline gelir.

Buradaki önemli nokta Python'un iki değeri bir değişken oluşturmadan  birbirleriyle değiştirmemize kolaylık sağlar.
Pythonda tuple unpacking sayesinde bu işlem şu şekilde gerçekleştirilebilir:

    a, b = b, a

Fonksiyonumuzda da aynı mantık kullanılmıştır.

### Yeni Kolon Sıralamasının DataFrame'e Uygulanması

Kolonların yeni sıralaması `columns` listesinde oluşturulduktan sonra bu sıralamayı gerçek DataFrame'e uyguluyoruz:

    df = df[columns]

Burada DataFrame'in kolonlarını `columns` listesindeki sıraya göre seçiyoruz.

Örneğin:

    columns = [
        "email",
        "age",
        "city",
        "name"
    ]

ise:

    df[columns]

DataFrame'in kolonlarını tam olarak bu sıraya göre getirir.

Örneğin başlangıçta:

    name | age | city | email

şeklinde olan DataFrame:

    email | age | city | name

haline gelir.

Burada en çok dikkat edilmesi gereken nokta kolonlar tümüyle değişmektedir içerisindeki değerlerin değiştirilmesi değildir.
Sadece kolonların DataFrame içerisindeki sırası değiştirilir.

### Fonksiyonun Çıktısı

    return df, (first_column, second_column)

Fonksiyon iki değer döndürür.

İlk değer `df` kolonları değiştirilmiş DataFrame'dir.
İkinci değer `(first_column, second_column)` ise işlem yapılan kolonları gösteren tuple'dır.

## Kullanım Örneği

Bu fonksiyonu kullanmak için öncelikle Pandas ile bir DataFrame oluşturabilir ve daha sonra `swap_columns()` fonksiyonuna yerlerini değiştirmek istediğimiz iki kolonun ismini gönderebiliriz.

    import pandas as pd

    from swap_columns import swap_columns

    df = pd.DataFrame({
        "name": ["Ali", "Ayşe", "Mehmet"],
        "age": [25, 30, 35],
        "city": ["Ankara", "İzmir", "Bursa"],
        "email": [
            "ali@example.com",
            "ayse@example.com",
            "mehmet@example.com"
        ]
    })

    swapped_df, swapped_columns = swap_columns(
        df,
        "name",
        "email"
    )

    print(swapped_df)

    # Yerleri değiştirilen kolonları gösterir.
    print(swapped_columns)

Fonksiyon çağrısından önce kolon sıralaması:

    name
    age
    city
    email

şeklindedir.

Fonksiyon:

    swap_columns(
        df,
        "name",
        "email"
    )

şeklinde çalıştırıldığında `name` ve `email` kolonlarının yerleri değiştirilir.

Yeni kolon sıralaması:

    email
    age
    city
    name

şeklinde olur.

`swapped_df` değişkeni yeni kolon sıralamasına sahip DataFrame'i,

`swapped_columns` değişkeni ise:

    ("name", "email")

şeklinde yerleri değiştirilen kolonları içerir.

## Kısaca Fonksiyonun Çalışma Akışı

Fonksiyonun tamamını mantıksal olarak şu şekilde özetleyebiliriz:

Bir DataFrame üzerinden alınan kolon adları ile DataFrame'deki kolonların yerleri değiştirilmektedir. 
Bu yapı sayesinde fonksiyon yalnızca kolonların yerlerini değiştiren basit bir işlem olmaktan çıkarak, girdileri doğrulayan, hatalı kullanımları yakalayan ve işlem sonucunu açık şekilde döndüren daha güvenli ve yeniden kullanılabilir bir veri temizleme fonksiyonu haline gelmektedir.