# Remove Duplicates

<div align="center">
  <img src="./remove_duplicates.png" alt="Remove Duplicates Function" width="700">
</div>

### Fonksiyonun Temel Amacı

Bu fonksiyonun temel amacı, elimizdeki veriler içerisinde birebir tekrar eden satırları, seçilen kolona veya kolonlara göre ya da tüm kolonlarda aynı olan satırları kaldırmaktır.

    import pandas as pd

import kelimesi ile bir kütüphaneyi veya bir programı kullanmak istediğimizi belirtiyoruz. Burada veri işlemlerini gerçekleştirebilmek için Pandas kütüphanesini programımıza dahil ediyoruz.

Sonunda bulunan "as pd" ise kod yazımında kullanım kolaylığı sağlamaktadır.

pandas.DataFrame yerine artık pd.DataFrame şeklinde kullanacağız. Burada Pandas’ın adını kodlarımız içerisinde istediğimiz şekilde değiştirebiliriz.

import pandas as data şeklinde de kullanabilir ve daha sonra data.DataFrame şeklinde kullanabiliriz.

Kısaca, as kullanarak Pandas kütüphanesi için kod içerisinde kullanacağımız kısa ismi belirliyoruz.

### Fonksiyonun Oluşturulması

    def remove_duplicates(
        df: pd.DataFrame,
        subset: str | list[str] | None = None
    ) -> tuple[pd.DataFrame, int]:

Bu blok fonksiyonumuzun giriş bölümüdür. Bunu bir metin olarak okumak istersek şöyle ifade edebiliriz, 
remove_duplicates adında bir fonksiyon oluşturuyoruz. Bu fonksiyonun çalışması için iki adet parametreye, yani iki adet girdiye ihtiyacımız var.

Bunlardan ilki df adında ki parametredir ve bir Pandas DataFrame olmalıdır.
Diğer parametre ise subset adındadır. Bu parametre bir string, yani tek bir kolon adı veya stringlerden oluşan bir liste olabilir. Subset parametresi için herhangi bir değer göndermezse varsayılan olarak None kullanılır.
Fonksiyonumuz çıktı olarak bir tuple döndürecektir. Bu tuple içerisinde bir adet DataFrame ve bir adet int, yani sayı bulunacaktır.

### DataFrame Tip Kontrolü

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "Parametre pandas DataFrame olmalıdır."
        )

isinstance bir değerin belirlenmiş bir veri tipinde olup olmadığını kontrol etmek için kullanılan Python fonksiyonudur.
isinstance(df, pd.DataFrame) ifadesini tek başına değerlendirecek olursak aslında şu soruyu soruyoruz, df değişkeni bir pd.DataFrame midir? Eğer doğruysa True, yanlış ise False döndürür.
Bu bağlamda doğru parametre aldığımızı kontrol etmek için if not ile kullanıyoruz.

Kısaca bu satırı şöyle okuyabiliriz, df değişkeni pd.DataFrame tipinde mi? Eğer değilse TypeError döndür ve kullanıcıya "Parametre pandas DataFrame olmalıdır." mesajını gönder.
Eğer df gerçekten bir Pandas DataFrame ise her hangi bir hata oluşturulmaz ve sonraki kod satırlarından devam eder.

### subset Parametresinin Kontrol Edilmesi

    if isinstance(subset, str):

        if subset not in df.columns:
            raise ValueError(f"The column '{subset}' does not exist.")

    elif isinstance(subset, list):

        missing_columns = []

        for col in subset:

            if col not in df.columns:
                missing_columns.append(col)

        if missing_columns:

            raise ValueError(
                f"The following column(s) are missing: {', '.join(missing_columns)}"
            )

    elif subset is not None:

        raise TypeError(
            "The subset parameter must be str, list[str], or None."
        )

Bu blokta fonksiyon içerisin de aldığımız subset parametresini kontrol ediyoruz. Çünkü parametere None, list veya string olmak üzere üç farklı durumdan birini bekliyoruz. Bu üç duruma karşılık farklı işlemler uygulamamız gerekiyor.

İlk if bloğumuzda subset parametresinin bir string olup olmadığına bakıyoruz.
Eğer subset bir string ise bunun tek bir kolon adı olduğunu kabul ediyoruz.

Örneğin `subset = "email"` Bu, DataFrame içerisindeki email kolonuna göre duplicate kontrolü yapacağımız anlamına gelir.
Ancak kullanıcının bize gerçekten var olan bir kolon adı gönderdiğinden emin olmamız gerekir.

Bu nedenle ikinci bir if kontrolü yapıyoruz:

    if subset not in df.columns

Burada gönderilen kolon adının DataFrame içerisinde bulunup bulunmadığını kontrol ediyoruz.
Eğer kolon mevcut değilse `raise ValueError(...)` ile hata oluşturuyoruz.

Hata mesajı kısaca kullanıcıya, vermiş olduğunuz kolon adı DataFrame içerisinde bulunmamaktadır. şeklinde bilgi veriyor.

subset bir liste ise eğer kullanıcı subset parametresi için bir list göndermişse bir den fazla kolon için işlem yapacağımızı anlıyoruz.

Örneğin `subset = ["name", "email"]` Bu durumda duplicate kontrolü name ve email kolonlarına göre yapılacaktır. 
Pandas, name ve email değerlerinin birlikte aynı olduğu satırları duplicate kabul eder.
Öncelikle gönderilen kolon isimleri arasında DataFrame içerisinde bulunmayanları tutmak için geçici bir liste oluşturuyoruz:

`missing_columns = []` Daha sonra subset listesi içerisindeki tüm kolon isimlerini for döngüsü ile tek tek alıyoruz `for col in subset:`
Daha sonra tekrar bir if kontrolü ile bu kolon isimlerinin DataFrame içerisinde bulunup bulunmadığını kontrol ediyoruz `if col not in df.columns:`
DataFrame içerisinde bulunmayan kolonları ise `missing_columns.append(col)` ile missing_columns adlı listemize ekliyoruz.

Daha sonra tekrar bir kontrol yapıyoruz `if missing_columns:` Burada missing_columns listesinin içerisinde herhangi bir değer olup olmadığını kontrol ediyoruz. Eğer liste boş değilse, bu bize kullanıcının var olmayan en az bir kolon adı gönderdiğini gösterir.
Bu durumda kullanıcıya hangi kolonların eksik olduğunu hata mesajı içerisinde gösteriyoruz:

    raise ValueError(
        f"The following column(s) are missing: {', '.join(missing_columns)}"
    )

Böylece kullanıcı yalnızca bir hata olduğunu değil, hangi kolon isimlerinin bulunamadığını da görebilir.

subset beklenen tiplerden biri değilse son olarak `elif subset is not None:` kontrolünü yapıyoruz.
Burada subset değerinin None olup olmadığına bakıyoruz. Eğer subset None değilse ve daha önceki kontrollerde str veya list olmadığı anlaşıldıysa, kullanıcı beklediğimiz veri tiplerinden birini göndermemiş demektir.

Bu durumda:

    raise TypeError(
        "The subset parameter must be str, list[str], or None."
    )

ile hata oluşturuyoruz.

Kısaca kullanıcıya subset parametresinin str, list[str] veya None olması gerektiğini bildiriyoruz.

Tüm kontrollerimizi yaptıktan sonra artık aldığımız DataFrame ve subset değerimiz ile gerekli duplicate, yani tekrar eden satırları temizleme işlemine geçebiliriz.

    before = len(df)
    df = df.drop_duplicates(subset=subset)
    after = len(df)
    removed_count = before - after
    
    return df, removed_count

Öncelikle DataFrame içerisindeki toplam satır sayısını len() fonksiyonu ile alıyoruz `before = len(df)` Bu değeri before değişkeninde saklıyoruz. Bunu sonraki satırlarda kullanacağız.

`df = df.drop_duplicates(subset=subset)` satırı ile duplicate kayıtları temizliyoruz. drop_duplicates(), Pandas kütüphanesinin bize sunduğu bir metottur. Bu metot içerisinde subset parametresini kullanarak duplicate kontrolünün hangi kolon veya kolonlara göre yapılacağını belirleyebiliriz.

`subset = "email"` verirsek yalnızca email kolonuna göre duplicate kontrolü yapılır.

Birden fazla kolon göndermek istersek `subset = ["name", "email"]` şeklinde kullanabiliriz. Eğer subset = None ise bütün kolonlar dikkate alınır.

### Pandas keep parametresi

drop_duplicates() metodunun önemli parametrelerinden biri de keep parametresidir.
Bu parametre duplicate kayıtlarla karşılaşıldığında hangi kaydın tutulacağını belirler.
`keep="first"` varsayılan değerdir. Aynı olan satırlardan ilkini tutar, sonraki tekrarları siler.

    df.drop_duplicates(keep="first")

`keep="last"` Aynı olan satırlardan sonuncusunu tutar, önceki tekrarları siler.

    df.drop_duplicates(keep="last")

`keep=False` Aynı olan tüm satırları siler ve hiçbir duplicate kaydı bırakmaz.

    df.drop_duplicates(keep=False)

Eğer keep parametresine herhangi bir değer verilmezse varsayılan olarak "first" kabul edilir.
Genellikle özel bir ihtiyacımız olmadığı sürece varsayılan first kullanımı yeterlidir. Çünkü duplicate kayıtların tamamını silmek istemeyebiliriz ve gereksiz veri kaybından kaçınmak isteriz. Bu fonksiyonumuzda keep parametresini ayrıca belirtmediğimiz için Pandas’ın varsayılan değeri olan "first" kullanılır.

df değişkeninin güncellenmesi sırasında burada dikkat edilmesi gereken bir diğer nokta `df = df.drop_duplicates(subset=subset)` satırında elde ettiğimiz yeni DataFrame’i tekrar df değişkeninin üzerine yazıyoruz. Yani artık df değişkenimiz fonksiyona ilk gönderilen DataFrame ile aynı değildir. Duplicate kayıtlar temizlendikten sonraki, güncellenmiş DataFrame’i temsil etmektedir.

after Değişkeni duplicate kayıtları temizledikten sonra güncellenmiş DataFrame’in satır sayısını tekrar alıyoruz `after = len(df)`
Bunun temel amacı fonksiyonumuzun döndüreceği removed_count değerini hesaplamaktır.

    removed_count = before - after

Burada ilk DataFrame’in satır sayısından duplicate kayıtlar temizlendikten sonraki DataFrame’in satır sayısını çıkarıyoruz. İlk DataFrame satır sayısı - Son DataFrame satır sayısı = Silinen satır sayısı Örneğin başlangıçta 100 satırımız varsa ve duplicate kayıtları temizledikten sonra 95 satır kaldıysa 5 silinen satır var demektir.

    return df, removed_count

ile fonksiyonumuz iki değer döndürür. İlk çıktımız olan df duplicate kayıtları temizlenmiş DataFrame’dir. İkinci çıktımız olan removed_count kaç adet duplicate satırın kaldırıldığını gösteren sayıdır. Dolayısıyla fonksiyonumuzun çıktısı temizlenmiş DataFrame ve Silinen satır sayısı şeklindedir.

## Kullanım Örneği

Bu fonksiyonu kullanmak için öncelikle Pandas ile bir DataFrame oluşturabilir ve daha sonra remove_duplicates() fonksiyonuna gönderebiliriz.

    import pandas as pd

    from remove_duplicates import remove_duplicates

    df = pd.DataFrame({
        "name": ["Ali", "Ayşe", "Ali", "Mehmet"],
        "age": [25, 30, 25, 35],
        "city": ["Ankara", "İzmir", "Ankara", "Bursa"]
    })

    # Bütün kolonlara göre duplicate kayıtları temizler.
    cleaned_df, removed_count = remove_duplicates(df)

    print(cleaned_df)
    # Kaç adet duplicate satırın silindiğini gösterir.
    print(f"Removed rows: {removed_count}")

Bu örnekte Ali, 25 ve Ankara değerlerine sahip iki satır tamamen aynı olduğu için duplicate olarak kabul edilir.
Fonksiyon ilk duplicate kaydını tutar ve tekrar eden diğer kaydı kaldırır.
Sonuç olarak cleaned_df temizlenmiş DataFrame’i, removed_count ise kaç satırın kaldırıldığını gösterir.
