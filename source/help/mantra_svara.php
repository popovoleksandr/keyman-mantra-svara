<?php
  $pagename = 'Mantra Svara Keyboard Help';
  $pagetitle = $pagename;
  require_once('header.php');
?>
<style>
  kbd { white-space: nowrap; }
  .big { font-size: 1.35em; }
</style>
<p><b>English</b> | <a href="mantra_svara_ru.php">Русский</a> | <a href="mantra_svara_uk.php">Українська</a> | <a href="mantra_svara_hi.php">हिन्दी</a> | <a href="mantra_svara_bn.php">বাংলা</a></p>
<p>Five keyboards for typing Sanskrit mantras with svara marks. Three type transliteration, in Latin and Cyrillic (Russian and Ukrainian); the Hindi keyboard types Devanagari and the Bengali keyboard types Bengali script. The typing rules follow The Heidelberg Input Solution.</p>

<h2>Installing and switching</h2>
<p><b>Windows.</b> Install Keyman from keyman.com/windows. Double-click <b>mantra_svara.kmp</b> and click Install. To switch keyboards press left <kbd>Alt</kbd> + <kbd>Shift</kbd>, or click the Keyman icon near the clock. The same icon opens the On Screen Keyboard.</p>
<p><b>macOS.</b> Install Keyman from keyman.com/mac and allow it in System Settings → Privacy &amp; Security → Accessibility. Double-click <b>mantra_svara.kmp</b> and click Yes. Choose the keyboard in the Input menu, under Keyman. Where this manual says right Alt, use the right <kbd>Option</kbd> key.</p>
<p><b>Linux.</b> Install Keyman from keyman.com/linux. Run <kbd>km-config</kbd>, click Install and choose <b>mantra_svara.kmp</b>. To switch keyboards press <kbd>Super</kbd> + <kbd>Space</kbd>. On Omarchy run <kbd>linux/install-omarchy.sh</kbd> from the project folder instead, and switch with <kbd>Super</kbd> + <kbd>I</kbd>; the bar shows ॐLA, ॐRU, ॐUK, ॐHI or ॐBN.</p>
<p><b>Android, iPhone, iPad.</b> Install Keyman from Google Play or the App Store. Download <b>mantra_svara.kmp</b> to the device and open it with Keyman; or, in the settings of Keyman, choose Install Keyboard or Dictionary (Android) or Install From File (iPhone, iPad). To type in other apps, make Keyman a keyboard of the system. Android: in the Keyman menu choose Get Started → Enable Keyman as system-wide keyboard. iPhone, iPad: Settings → General → Keyboard → Keyboards → Add New Keyboard → Keyman, then switch on Allow Full Access. The globe key switches keyboards; hold it for the list.</p>
<p><b>On a phone</b> the typing rules are the same; only the keys are placed differently. The letters are where a phone has them. Above them is a row of signs: <kbd>`</kbd> <kbd>~</kbd> <kbd>_</kbd> <kbd>'</kbd> <kbd>-</kbd> <kbd>+</kbd>, the daṇḍa and the three svara keys, marked ◌̂ ◌̌ ◌̍. The <kbd>123</kbd> key opens the digits and the other signs. Shift is for one letter; tap it twice for capitals only.</p>
<p>The package adds five keyboards. Each types its own letters, but the typing rules are the same in all of them: <kbd>.s</kbd> and <kbd>.ш</kbd>, <kbd>`m</kbd> and <kbd>`м</kbd>, <kbd>a/</kbd> and <kbd>а/</kbd>. The Hindi and Bengali keyboards are typed with the keys of the Latin one: <kbd>k.r.s.na</kbd> gives kṛṣṇa, कृष्ण and কৃষ্ণ.</p>

<h2>Svaras</h2>
<p>Type the letter first, then the svara key.</p>
<table>
<tr><th>Svara</th><th>Keys, Latin</th><th>Result</th><th>Keys, Russian</th><th>Result</th></tr>
<tr><td>udātta, high</td><td><kbd>a/</kbd> <kbd>aa/</kbd> <kbd>.r/</kbd></td><td class=big>â&nbsp; ā̂&nbsp; ṛ̂</td><td><kbd>а/</kbd> <kbd>аа/</kbd> <kbd>.р/</kbd></td><td class=big>а̂&nbsp; а̄̂&nbsp; р̣̂</td></tr>
<tr><td>dīrgha-udātta</td><td><kbd>aa//</kbd> <kbd>o//</kbd> <kbd>m//</kbd></td><td class=big>ā̂̂&nbsp; ô̂&nbsp; m̂̂</td><td><kbd>аа//</kbd> <kbd>о//</kbd> <kbd>м//</kbd></td><td class=big>а̄̂̂&nbsp; о̂̂&nbsp; м̂̂</td></tr>
<tr><td>anudātta, low</td><td><kbd>a\</kbd> <kbd>aa\</kbd> <kbd>.r\</kbd></td><td class=big>ǎ&nbsp; ā̌&nbsp; ṛ̌</td><td><kbd>а\</kbd> <kbd>аа\</kbd> <kbd>.р\</kbd></td><td class=big>а̌&nbsp; а̄̌&nbsp; р̣̌</td></tr>
<tr><td>atinīca, lower still</td><td><kbd>a\\</kbd> <kbd>aa\\</kbd></td><td class=big>ǎ̌&nbsp; ā̌̌</td><td><kbd>а\\</kbd> <kbd>аа\\</kbd></td><td class=big>а̌̌&nbsp; а̄̌̌</td></tr>
<tr><td>pracaya (Ṛg Veda, short vowels only)</td><td><kbd>a!</kbd> <kbd>i!</kbd> <kbd>.r!</kbd></td><td class=big>a̍&nbsp; i̍&nbsp; ṛ̍</td><td><kbd>а!</kbd> <kbd>и!</kbd> <kbd>.р!</kbd></td><td class=big>а̍&nbsp; и̍&nbsp; р̣̍</td></tr>
<tr><td>kampa</td><td><kbd>1\</kbd> <kbd>3\</kbd></td><td class=big>1̱̍&nbsp; 3̱̍</td><td><kbd>1\</kbd> <kbd>3\</kbd></td><td class=big>1̱̍&nbsp; 3̱̍</td></tr>
<tr><td>svarita, level</td><td>no mark</td><td class=big>a</td><td>no mark</td><td class=big>а</td></tr>
</table>
<p>On the Hindi and Bengali keyboards the same keys type the same marks after Devanagari and Bengali letters. The svara is typed after the whole syllable. Ordinary fonts of these scripts do not have these marks: use the fonts Mantra Svara Devanagari and Mantra Svara Bengali, which come with the package (see Fonts below).</p>
<table>
<tr><th>Svara</th><th>Keys, Hindi and Bengali</th><th>Hindi</th><th>Bengali</th></tr>
<tr><td>udātta, high</td><td><kbd>ka/</kbd> <kbd>kaa/</kbd> <kbd>k.r/</kbd></td><td class=big>क̂&nbsp; का̂&nbsp; कृ̂</td><td class=big>ক̂&nbsp; কা̂&nbsp; কৃ̂</td></tr>
<tr><td>dīrgha-udātta</td><td><kbd>kaa//</kbd> <kbd>ko//</kbd> <kbd>m//</kbd></td><td class=big>का̂̂&nbsp; को̂̂&nbsp; म्̂̂</td><td class=big>কা̂̂&nbsp; কো̂̂&nbsp; ম্̂̂</td></tr>
<tr><td>anudātta, low</td><td><kbd>ka\</kbd> <kbd>kaa\</kbd> <kbd>k.r\</kbd></td><td class=big>क̌&nbsp; का̌&nbsp; कृ̌</td><td class=big>ক̌&nbsp; কা̌&nbsp; কৃ̌</td></tr>
<tr><td>atinīca, lower still</td><td><kbd>ka\\</kbd> <kbd>kaa\\</kbd></td><td class=big>क̌̌&nbsp; का̌̌</td><td class=big>ক̌̌&nbsp; কা̌̌</td></tr>
<tr><td>pracaya (Ṛg Veda, short vowels only)</td><td><kbd>ka!</kbd> <kbd>ki!</kbd> <kbd>k.r!</kbd></td><td class=big>क̍&nbsp; कि̍&nbsp; कृ̍</td><td class=big>ক̍&nbsp; কি̍&nbsp; কৃ̍</td></tr>
<tr><td>kampa</td><td><kbd>1\</kbd> <kbd>3\</kbd></td><td class=big>१̱̍&nbsp; ३̱̍</td><td class=big>১̱̍&nbsp; ৩̱̍</td></tr>
<tr><td>svarita, level</td><td>no mark</td><td class=big>क</td><td class=big>ক</td></tr>
</table>
<p>The svara may be typed before or after anusvāra and visarga: <kbd>na/.h</kbd> and <kbd>na.h/</kbd> both give नः̂.</p>
<p><b>Where the svara keys are.</b> Latin, Hindi and Bengali keyboards: <kbd>/</kbd> is next to the right Shift, <kbd>\</kbd> is above Enter. Russian and Ukrainian keyboards: both are on the key above Enter: <kbd>\</kbd> alone, <kbd>/</kbd> with Shift. <kbd>!</kbd> is Shift + 1 everywhere. The <kbd>/</kbd>, <kbd>*</kbd> and digit keys of the numeric keypad work too. On a phone they are the three keys at the right end of the top row, marked ◌̂ ◌̌ ◌̍; among the digits the same keys are marked <kbd>/</kbd> <kbd>\</kbd> <kbd>!</kbd>.</p>
<ul>
<li><b>Wrong svara?</b> Press the right svara key: it replaces the mark. Backspace removes the mark and keeps the letter.</li>
<li><b>Need the plain sign after a letter?</b> Press once more than there are marks: <kbd>a///</kbd> → a/, <kbd>a\\\</kbd> → a\, <kbd>a!!</kbd> → a!.</li>
<li>Svaras go on vowels and on ḥ, ṁ, ṃ, m, n, m̐. For any other letter use the right Alt keys below.</li>
<li>In ai and au put the svara on the letter that carries it: <kbd>na/u</kbd> → nâu.</li>
</ul>

<h2>Mantra signs</h2>
<h3>Latin keyboard</h3>
<table>
<tr><th>Sign</th><th>Keys</th><th>Result</th></tr>
<tr><td>om</td><td><kbd>OM</kbd> (<kbd>OMM</kbd>: the letters OM)</td><td class=big>ॐ</td></tr>
<tr><td>daṇḍa, double daṇḍa</td><td>after a space: <kbd>\</kbd> <kbd>\\</kbd><br>anywhere: right Alt + <kbd>\</kbd>, once or twice<br><kbd>|</kbd> <kbd>||</kbd> (<kbd>|||</kbd>: plain |)</td><td class=big>।&nbsp; ॥</td></tr>
<tr><td>candrabindu</td><td><kbd>g~m</kbd> <kbd>g(~m)</kbd> <kbd>gm^^</kbd></td><td class=big>gm̐&nbsp; g(m̐)&nbsp; gm̐</td></tr>
<tr><td>avagraha</td><td><kbd>'sya</kbd> <kbd>``sya</kbd></td><td class=big>'sya</td></tr>
<tr><td>gāna note number (Sāma Veda)</td><td><kbd>o*4</kbd> <kbd>aa*20</kbd></td><td class=big>o⁴&nbsp; ā²⁰</td></tr>
<tr><td>gāna line above letters (Sāma Veda)</td><td><kbd>to*(yaa*)2i</kbd></td><td class=big>to˹yā˺2i</td></tr>
</table>
<h3>Russian keyboard</h3>
<table>
<tr><th>Sign</th><th>Keys</th><th>Result</th></tr>
<tr><td>om</td><td><kbd>ОМ</kbd> (<kbd>ОММ</kbd>: the letters ОМ)</td><td class=big>ॐ</td></tr>
<tr><td>daṇḍa, double daṇḍa</td><td>after a space: <kbd>\</kbd> <kbd>\\</kbd><br>anywhere: right Alt + <kbd>\</kbd>, once or twice</td><td class=big>।&nbsp; ॥</td></tr>
<tr><td>candrabindu</td><td><kbd>г~м</kbd> <kbd>г(~м)</kbd></td><td class=big>гм̐&nbsp; г(м̐)</td></tr>
<tr><td>avagraha</td><td><kbd>``сйа</kbd></td><td class=big>'сйа</td></tr>
<tr><td>gāna note number (Sāma Veda)</td><td><kbd>о*4</kbd> <kbd>аа*20</kbd></td><td class=big>о⁴&nbsp; а̄²⁰</td></tr>
<tr><td>gāna line above letters (Sāma Veda)</td><td><kbd>то*(йаа*)2и</kbd></td><td class=big>то˹йа̄˺2и</td></tr>
</table>
<h3>Ukrainian keyboard</h3>
<table>
<tr><th>Sign</th><th>Keys</th><th>Result</th></tr>
<tr><td>om</td><td><kbd>ОМ</kbd> (<kbd>ОММ</kbd>: the letters ОМ)</td><td class=big>ॐ</td></tr>
<tr><td>daṇḍa, double daṇḍa</td><td>after a space: <kbd>\</kbd> <kbd>\\</kbd><br>anywhere: right Alt + <kbd>\</kbd>, once or twice</td><td class=big>।&nbsp; ॥</td></tr>
<tr><td>candrabindu</td><td><kbd>гг~м</kbd> <kbd>гг(~м)</kbd></td><td class=big>ґм̐&nbsp; ґ(м̐)</td></tr>
<tr><td>avagraha</td><td><kbd>``сйа</kbd></td><td class=big>'сйа</td></tr>
<tr><td>gāna note number (Sāma Veda)</td><td><kbd>о*4</kbd> <kbd>аа*20</kbd></td><td class=big>о⁴&nbsp; а̄²⁰</td></tr>
<tr><td>gāna line above letters (Sāma Veda)</td><td><kbd>то*(йаа*)2і</kbd></td><td class=big>то˹йа̄˺2і</td></tr>
</table>
<h3>Hindi keyboard</h3>
<table>
<tr><th>Sign</th><th>Keys</th><th>Result</th></tr>
<tr><td>om</td><td><kbd>OM</kbd> (<kbd>OMM</kbd>: the letters ओम्)</td><td class=big>ॐ</td></tr>
<tr><td>daṇḍa, double daṇḍa</td><td>after a space: <kbd>\</kbd> <kbd>\\</kbd><br>anywhere: right Alt + <kbd>\</kbd>, once or twice<br><kbd>|</kbd> <kbd>||</kbd> (<kbd>|||</kbd>: plain |)</td><td class=big>।&nbsp; ॥</td></tr>
<tr><td>candrabindu</td><td><kbd>g~m</kbd> <kbd>maa~~</kbd> <kbd>maa^^</kbd></td><td class=big>ग्ँ&nbsp; माँ&nbsp; माँ</td></tr>
<tr><td>avagraha</td><td><kbd>'sya</kbd> <kbd>``sya</kbd></td><td class=big>ऽस्य</td></tr>
<tr><td>gāna note number (Sāma Veda)</td><td><kbd>o*4</kbd> <kbd>aa*20</kbd></td><td class=big>ओ꣤&nbsp; आ꣢꣠</td></tr>
<tr><td>gāna line above letters (Sāma Veda)</td><td><kbd>to*(yaa*)2i</kbd></td><td class=big>तो˹या˺२इ</td></tr>
</table>
<h3>Bengali keyboard</h3>
<table>
<tr><th>Sign</th><th>Keys</th><th>Result</th></tr>
<tr><td>om</td><td><kbd>OM</kbd> (<kbd>OMM</kbd>: the letters ওম্)</td><td class=big>ওঁ</td></tr>
<tr><td>daṇḍa, double daṇḍa</td><td>after a space: <kbd>\</kbd> <kbd>\\</kbd><br>anywhere: right Alt + <kbd>\</kbd>, once or twice<br><kbd>|</kbd> <kbd>||</kbd> (<kbd>|||</kbd>: plain |)</td><td class=big>।&nbsp; ॥</td></tr>
<tr><td>candrabindu</td><td><kbd>g~m</kbd> <kbd>maa~~</kbd> <kbd>maa^^</kbd></td><td class=big>গ্ঁ&nbsp; মাঁ&nbsp; মাঁ</td></tr>
<tr><td>avagraha</td><td><kbd>'sya</kbd> <kbd>``sya</kbd></td><td class=big>ঽস্য</td></tr>
<tr><td>gāna note number (Sāma Veda)</td><td><kbd>o*4</kbd> <kbd>aa*20</kbd></td><td class=big>ও⁴&nbsp; আ²⁰</td></tr>
<tr><td>gāna line above letters (Sāma Veda)</td><td><kbd>to*(yaa*)2i</kbd></td><td class=big>তো˹যা˺২ই</td></tr>
</table>

<h2>Transliteration: Latin keyboard</h2>
<table>
<tr><th>Group</th><th>Keys</th><th>Result</th></tr>
<tr><td>Long vowels</td><td><kbd>aa</kbd> <kbd>ii</kbd> <kbd>uu</kbd></td><td class=big>ā&nbsp; ī&nbsp; ū</td></tr>
<tr><td>Vocalic r, l</td><td><kbd>.r</kbd> <kbd>.rr</kbd> <kbd>.l</kbd> <kbd>.ll</kbd></td><td class=big>ṛ&nbsp; ṝ&nbsp; ḷ&nbsp; ḹ</td></tr>
<tr><td>Anusvāra, visarga</td><td><kbd>`m</kbd> <kbd>.m</kbd> <kbd>.h</kbd></td><td class=big>ṁ&nbsp; ṃ&nbsp; ḥ</td></tr>
<tr><td>Nasals</td><td><kbd>`n</kbd> <kbd>~n</kbd> <kbd>.n</kbd></td><td class=big>ṅ&nbsp; ñ&nbsp; ṇ</td></tr>
<tr><td>Retroflex</td><td><kbd>.t</kbd> <kbd>.d</kbd></td><td class=big>ṭ&nbsp; ḍ</td></tr>
<tr><td>Sibilants</td><td><kbd>`s</kbd> <kbd>.s</kbd></td><td class=big>ś&nbsp; ṣ</td></tr>
<tr><td>Line below</td><td><kbd>_l</kbd> <kbd>_r</kbd> <kbd>_d</kbd> <kbd>_k</kbd> <kbd>_kh</kbd></td><td class=big>ḻ&nbsp; ṟ&nbsp; ṟ&nbsp; k̲&nbsp; k̲h̲</td></tr>
<tr><td>Others</td><td><kbd>_g</kbd> <kbd>_j</kbd> <kbd>n+g</kbd> <kbd>*a</kbd></td><td class=big>ġ&nbsp; z&nbsp; ŋ&nbsp; ª</td></tr>
<tr><td>Short e, o</td><td><kbd>.e</kbd> <kbd>.o</kbd></td><td class=big>ĕ&nbsp; ŏ</td></tr>
<tr><td>Nasal vowel</td><td><kbd>a~~</kbd></td><td class=big>ã</td></tr>
<tr><td>Two short vowels</td><td><kbd>a+a</kbd> <kbd>i+i</kbd> <kbd>iii</kbd></td><td class=big>aa&nbsp; ii&nbsp; ii</td></tr>
<tr><td>Full stop, then a letter</td><td><kbd>i.+e.</kbd></td><td class=big>i.e.</td></tr>
<tr><td>Single quotes</td><td><kbd>''</kbd> <kbd>'''</kbd> <kbd>''''</kbd></td><td class=big>‘&nbsp; ’&nbsp; ‚</td></tr>
<tr><td>Double quotes</td><td><kbd>""</kbd> <kbd>"""</kbd> <kbd>""""</kbd></td><td class=big>“&nbsp; ”&nbsp; „</td></tr>
<tr><td>Angle quotes</td><td><kbd>&lt;&lt;</kbd> <kbd>&lt;&lt;&lt;</kbd> <kbd>&gt;&gt;</kbd> <kbd>&gt;&gt;&gt;</kbd></td><td class=big>‹&nbsp; «&nbsp; ›&nbsp; »</td></tr>
<tr><td>Dashes</td><td><kbd>--</kbd> <kbd>---</kbd></td><td class=big>–&nbsp; —</td></tr>
</table>
<p>Capital letters work the same way: <kbd>.S</kbd> → Ṣ, <kbd>`S</kbd> → Ś, <kbd>Aa</kbd> → Ā, <kbd>AA</kbd> → Ā.</p>

<h2>Transliteration: Russian keyboard</h2>
<p>The letters are in their usual Russian places. Only ё has moved: its key types <kbd>`</kbd> and <kbd>~</kbd>. ś is ш́; ṣ is ш̣, or plain ш if you write it without the dot. Right Alt + э types the apostrophe, right Alt + х and ъ type [ and ]. On a phone ъ is under ь: hold the key.</p>
<table>
<tr><th>Group</th><th>Keys</th><th>Result</th></tr>
<tr><td>Long vowels</td><td><kbd>аа</kbd> <kbd>ии</kbd> <kbd>уу</kbd></td><td class=big>а̄&nbsp; ӣ&nbsp; ӯ</td></tr>
<tr><td>Vocalic r, l</td><td><kbd>.р</kbd> <kbd>.рр</kbd> <kbd>.л</kbd> <kbd>.лл</kbd></td><td class=big>р̣&nbsp; р̣̄&nbsp; л̣&nbsp; л̣̄</td></tr>
<tr><td>Anusvāra, visarga</td><td><kbd>`м</kbd> <kbd>.м</kbd> <kbd>.х</kbd></td><td class=big>м̇&nbsp; м̣&nbsp; х̣</td></tr>
<tr><td>Nasals</td><td><kbd>`н</kbd> <kbd>~н</kbd> <kbd>.н</kbd></td><td class=big>н̇&nbsp; н̃&nbsp; н̣</td></tr>
<tr><td>Retroflex</td><td><kbd>.т</kbd> <kbd>.д</kbd></td><td class=big>т̣&nbsp; д̣</td></tr>
<tr><td>Sibilants</td><td><kbd>`ш</kbd> <kbd>.ш</kbd></td><td class=big>ш́&nbsp; ш̣</td></tr>
<tr><td>Line below</td><td><kbd>_л</kbd> <kbd>_р</kbd> <kbd>_д</kbd> <kbd>_к</kbd> <kbd>_кх</kbd></td><td class=big>л̱&nbsp; р̱&nbsp; р̱&nbsp; к̲&nbsp; к̲х̲</td></tr>
<tr><td>Others</td><td><kbd>_г</kbd> <kbd>н+г</kbd> <kbd>*а</kbd></td><td class=big>г̇&nbsp; ӈ&nbsp; ª</td></tr>
<tr><td>Short e, o</td><td><kbd>.е</kbd> <kbd>.о</kbd></td><td class=big>ӗ&nbsp; о̆</td></tr>
<tr><td>Nasal vowel</td><td><kbd>а~~</kbd></td><td class=big>а̃</td></tr>
<tr><td>Two short vowels</td><td><kbd>а+а</kbd> <kbd>и+и</kbd> <kbd>иии</kbd></td><td class=big>аа&nbsp; ии&nbsp; ии</td></tr>
<tr><td>Full stop, then a letter</td><td><kbd>т.+д.</kbd> <kbd>т.+е.</kbd></td><td class=big>т.д.&nbsp; т.е.</td></tr>
<tr><td>Quotes</td><td><kbd>""</kbd> <kbd>"""</kbd> <kbd>""""</kbd> <kbd>"""""</kbd></td><td class=big>«&nbsp; »&nbsp; „&nbsp; “</td></tr>
<tr><td>Dashes</td><td><kbd>--</kbd> <kbd>---</kbd></td><td class=big>–&nbsp; —</td></tr>
<tr><td>The letter ё</td><td><kbd>`е</kbd> <kbd>`Е</kbd></td><td class=big>ё&nbsp; Ё</td></tr>
<tr><td>Apostrophe, avagraha</td><td><kbd>``</kbd></td><td class=big>'</td></tr>
</table>
<p>Capital letters work the same way: <kbd>.Р</kbd> → Р̣, <kbd>`Ш</kbd> → Ш́, <kbd>Аа</kbd> → А̄, <kbd>АА</kbd> → А̄.</p>

<h2>Transliteration: Ukrainian keyboard</h2>
<p>The letters are in their usual Ukrainian places. The key left of 1 types <kbd>`</kbd> and <kbd>~</kbd>, and ґ is typed as <kbd>гг</kbd> or with right Alt + г. ś is ш́; ṣ is ш̣, or plain ш if you write it without the dot. Right Alt + є types the apostrophe, right Alt + х and ї type [ and ]. On a phone ґ is also under г: hold the key.</p>
<table>
<tr><th>Group</th><th>Keys</th><th>Result</th></tr>
<tr><td>Long vowels</td><td><kbd>аа</kbd> <kbd>іі</kbd> <kbd>уу</kbd></td><td class=big>а̄&nbsp; і̄&nbsp; ӯ</td></tr>
<tr><td>Vocalic r, l</td><td><kbd>.р</kbd> <kbd>.рр</kbd> <kbd>.л</kbd> <kbd>.лл</kbd></td><td class=big>р̣&nbsp; р̣̄&nbsp; л̣&nbsp; л̣̄</td></tr>
<tr><td>Anusvāra, visarga</td><td><kbd>`м</kbd> <kbd>.м</kbd> <kbd>.х</kbd></td><td class=big>м̇&nbsp; м̣&nbsp; х̣</td></tr>
<tr><td>Nasals</td><td><kbd>`н</kbd> <kbd>~н</kbd> <kbd>.н</kbd></td><td class=big>н̇&nbsp; н̃&nbsp; н̣</td></tr>
<tr><td>Retroflex</td><td><kbd>.т</kbd> <kbd>.д</kbd></td><td class=big>т̣&nbsp; д̣</td></tr>
<tr><td>Sibilants</td><td><kbd>`ш</kbd> <kbd>.ш</kbd></td><td class=big>ш́&nbsp; ш̣</td></tr>
<tr><td>Line below</td><td><kbd>_л</kbd> <kbd>_р</kbd> <kbd>_д</kbd> <kbd>_к</kbd> <kbd>_кх</kbd></td><td class=big>л̱&nbsp; р̱&nbsp; р̱&nbsp; к̲&nbsp; к̲х̲</td></tr>
<tr><td>Others</td><td><kbd>_г</kbd> <kbd>н+г</kbd> <kbd>*а</kbd></td><td class=big>г̇&nbsp; ӈ&nbsp; ª</td></tr>
<tr><td>Short e, o</td><td><kbd>.е</kbd> <kbd>.о</kbd></td><td class=big>ӗ&nbsp; о̆</td></tr>
<tr><td>Nasal vowel</td><td><kbd>а~~</kbd></td><td class=big>а̃</td></tr>
<tr><td>Two short vowels</td><td><kbd>а+а</kbd> <kbd>і+і</kbd> <kbd>ііі</kbd></td><td class=big>аа&nbsp; іі&nbsp; іі</td></tr>
<tr><td>Full stop, then a letter</td><td><kbd>т.+д.</kbd></td><td class=big>т.д.</td></tr>
<tr><td>Quotes</td><td><kbd>""</kbd> <kbd>"""</kbd> <kbd>""""</kbd> <kbd>"""""</kbd></td><td class=big>«&nbsp; »&nbsp; „&nbsp; “</td></tr>
<tr><td>Dashes</td><td><kbd>--</kbd> <kbd>---</kbd></td><td class=big>–&nbsp; —</td></tr>
<tr><td>The letter ґ</td><td><kbd>гг</kbd> <kbd>ГГ</kbd></td><td class=big>ґ&nbsp; Ґ</td></tr>
<tr><td>Two letters г</td><td><kbd>г+г</kbd></td><td class=big>гг</td></tr>
<tr><td>Apostrophe, avagraha</td><td><kbd>``</kbd></td><td class=big>'</td></tr>
</table>
<p>Capital letters work the same way: <kbd>.Р</kbd> → Р̣, <kbd>`Ш</kbd> → Ш́, <kbd>Аа</kbd> → А̄, <kbd>АА</kbd> → А̄.</p>

<h2>Letters: Hindi keyboard</h2>
<p>Type the word as it is written in transliteration, with the keys of the Latin keyboard. A consonant comes with a virama, which the vowel after it takes away: <kbd>k</kbd> → क्, <kbd>ka</kbd> → क, <kbd>kaa</kbd> → का. So type the a of every consonant, also where Hindi does not pronounce it: <kbd>raama</kbd> → राम, <kbd>karanaa</kbd> → करना. Capital letters type the same as small ones; only ॐ is typed in capitals.</p>
<table>
<tr><th>Group</th><th>Keys</th><th>Result</th></tr>
<tr><td>Vowels</td><td><kbd>a</kbd> <kbd>aa</kbd> <kbd>i</kbd> <kbd>ii</kbd> <kbd>u</kbd> <kbd>uu</kbd> <kbd>e</kbd> <kbd>ai</kbd> <kbd>o</kbd> <kbd>au</kbd></td><td class=big>अ&nbsp; आ&nbsp; इ&nbsp; ई&nbsp; उ&nbsp; ऊ&nbsp; ए&nbsp; ऐ&nbsp; ओ&nbsp; औ</td></tr>
<tr><td>Vowel signs</td><td><kbd>ka</kbd> <kbd>kaa</kbd> <kbd>ki</kbd> <kbd>kii</kbd> <kbd>ku</kbd> <kbd>kuu</kbd> <kbd>ke</kbd> <kbd>kai</kbd> <kbd>ko</kbd> <kbd>kau</kbd></td><td class=big>क&nbsp; का&nbsp; कि&nbsp; की&nbsp; कु&nbsp; कू&nbsp; के&nbsp; कै&nbsp; को&nbsp; कौ</td></tr>
<tr><td>Vocalic r, l</td><td><kbd>.r</kbd> <kbd>.rr</kbd> <kbd>.l</kbd> <kbd>.ll</kbd> <kbd>k.r</kbd></td><td class=big>ऋ&nbsp; ॠ&nbsp; ऌ&nbsp; ॡ&nbsp; कृ</td></tr>
<tr><td>Anusvāra, visarga</td><td><kbd>ka`m</kbd> <kbd>ka.m</kbd> <kbd>ka.h</kbd></td><td class=big>कं&nbsp; कं&nbsp; कः</td></tr>
<tr><td>ka-varga</td><td><kbd>ka</kbd> <kbd>kha</kbd> <kbd>ga</kbd> <kbd>gha</kbd> <kbd>`na</kbd></td><td class=big>क&nbsp; ख&nbsp; ग&nbsp; घ&nbsp; ङ</td></tr>
<tr><td>ca-varga</td><td><kbd>ca</kbd> <kbd>cha</kbd> <kbd>ja</kbd> <kbd>jha</kbd> <kbd>~na</kbd></td><td class=big>च&nbsp; छ&nbsp; ज&nbsp; झ&nbsp; ञ</td></tr>
<tr><td>ṭa-varga</td><td><kbd>.ta</kbd> <kbd>.tha</kbd> <kbd>.da</kbd> <kbd>.dha</kbd> <kbd>.na</kbd></td><td class=big>ट&nbsp; ठ&nbsp; ड&nbsp; ढ&nbsp; ण</td></tr>
<tr><td>ta-varga</td><td><kbd>ta</kbd> <kbd>tha</kbd> <kbd>da</kbd> <kbd>dha</kbd> <kbd>na</kbd></td><td class=big>त&nbsp; थ&nbsp; द&nbsp; ध&nbsp; न</td></tr>
<tr><td>pa-varga</td><td><kbd>pa</kbd> <kbd>pha</kbd> <kbd>ba</kbd> <kbd>bha</kbd> <kbd>ma</kbd></td><td class=big>प&nbsp; फ&nbsp; ब&nbsp; भ&nbsp; म</td></tr>
<tr><td>Semivowels</td><td><kbd>ya</kbd> <kbd>ra</kbd> <kbd>la</kbd> <kbd>va</kbd></td><td class=big>य&nbsp; र&nbsp; ल&nbsp; व</td></tr>
<tr><td>Sibilants, h</td><td><kbd>`sa</kbd> <kbd>.sa</kbd> <kbd>sa</kbd> <kbd>ha</kbd></td><td class=big>श&nbsp; ष&nbsp; स&nbsp; ह</td></tr>
<tr><td>Conjuncts</td><td><kbd>k.sa</kbd> <kbd>j~na</kbd> <kbd>`sra</kbd> <kbd>tra</kbd> <kbd>dya</kbd></td><td class=big>क्ष&nbsp; ज्ञ&nbsp; श्र&nbsp; त्र&nbsp; द्य</td></tr>
<tr><td>Letters with a nukta</td><td><kbd>_ra</kbd> <kbd>_rha</kbd> <kbd>qa</kbd> <kbd>_kha</kbd> <kbd>_ga</kbd> <kbd>za</kbd> <kbd>fa</kbd></td><td class=big>ड़&nbsp; ढ़&nbsp; क़&nbsp; ख़&nbsp; ग़&nbsp; ज़&nbsp; फ़</td></tr>
<tr><td>ḷa</td><td><kbd>_la</kbd></td><td class=big>ळ</td></tr>
<tr><td>Short e, o</td><td><kbd>.e</kbd> <kbd>.o</kbd> <kbd>k.e</kbd> <kbd>k.o</kbd></td><td class=big>ऎ&nbsp; ऒ&nbsp; कॆ&nbsp; कॊ</td></tr>
<tr><td>Two vowels in a row</td><td><kbd>ka+i</kbd> <kbd>kaii</kbd> <kbd>a+u</kbd></td><td class=big>कइ&nbsp; कई&nbsp; अउ</td></tr>
<tr><td>k and h apart</td><td><kbd>k+ha</kbd></td><td class=big>क्ह</td></tr>
<tr><td>Digits</td><td><kbd>1</kbd> <kbd>2</kbd> <kbd>3</kbd></td><td class=big>१&nbsp; २&nbsp; ३</td></tr>
<tr><td>Latin digits</td><td>right Alt + <kbd>1</kbd> <kbd>2</kbd> <kbd>3</kbd></td><td class=big>1&nbsp; 2&nbsp; 3</td></tr>
<tr><td>Full stop, then a letter</td><td><kbd>.+ta</kbd></td><td class=big>.त</td></tr>
<tr><td>Quotes</td><td><kbd>''</kbd> <kbd>'''</kbd> <kbd>""</kbd> <kbd>"""</kbd></td><td class=big>‘&nbsp; ’&nbsp; “&nbsp; ”</td></tr>
<tr><td>Dashes</td><td><kbd>--</kbd> <kbd>---</kbd></td><td class=big>–&nbsp; —</td></tr>
</table>
<p><b>Fonts.</b> Use Mantra Svara Devanagari, which comes with the package: other Devanagari fonts do not have the svara marks. It draws the gāna note numbers above the letters.</p>

<h2>Letters: Bengali keyboard</h2>
<p>The keys are the same as on the Hindi keyboard: <kbd>k</kbd> → ক্, <kbd>ka</kbd> → ক, <kbd>kaa</kbd> → কা, <kbd>raama</kbd> → রাম. Without a vowel <kbd>t</kbd> gives ৎ; before a vowel and in the conjuncts ত্ত ত্থ ত্ন ত্ম ত্য ত্র ত্ব it becomes ত. <kbd>b</kbd> and <kbd>v</kbd> both give ব. <kbd>y</kbd> gives য; for য় type <kbd>`y</kbd>.</p>
<table>
<tr><th>Group</th><th>Keys</th><th>Result</th></tr>
<tr><td>Vowels</td><td><kbd>a</kbd> <kbd>aa</kbd> <kbd>i</kbd> <kbd>ii</kbd> <kbd>u</kbd> <kbd>uu</kbd> <kbd>e</kbd> <kbd>ai</kbd> <kbd>o</kbd> <kbd>au</kbd></td><td class=big>অ&nbsp; আ&nbsp; ই&nbsp; ঈ&nbsp; উ&nbsp; ঊ&nbsp; এ&nbsp; ঐ&nbsp; ও&nbsp; ঔ</td></tr>
<tr><td>Vowel signs</td><td><kbd>ka</kbd> <kbd>kaa</kbd> <kbd>ki</kbd> <kbd>kii</kbd> <kbd>ku</kbd> <kbd>kuu</kbd> <kbd>ke</kbd> <kbd>kai</kbd> <kbd>ko</kbd> <kbd>kau</kbd></td><td class=big>ক&nbsp; কা&nbsp; কি&nbsp; কী&nbsp; কু&nbsp; কূ&nbsp; কে&nbsp; কৈ&nbsp; কো&nbsp; কৌ</td></tr>
<tr><td>Vocalic r, l</td><td><kbd>.r</kbd> <kbd>.rr</kbd> <kbd>.l</kbd> <kbd>.ll</kbd> <kbd>k.r</kbd></td><td class=big>ঋ&nbsp; ৠ&nbsp; ঌ&nbsp; ৡ&nbsp; কৃ</td></tr>
<tr><td>Anusvāra, visarga</td><td><kbd>ka`m</kbd> <kbd>ka.m</kbd> <kbd>ka.h</kbd></td><td class=big>কং&nbsp; কং&nbsp; কঃ</td></tr>
<tr><td>ka-varga</td><td><kbd>ka</kbd> <kbd>kha</kbd> <kbd>ga</kbd> <kbd>gha</kbd> <kbd>`na</kbd></td><td class=big>ক&nbsp; খ&nbsp; গ&nbsp; ঘ&nbsp; ঙ</td></tr>
<tr><td>ca-varga</td><td><kbd>ca</kbd> <kbd>cha</kbd> <kbd>ja</kbd> <kbd>jha</kbd> <kbd>~na</kbd></td><td class=big>চ&nbsp; ছ&nbsp; জ&nbsp; ঝ&nbsp; ঞ</td></tr>
<tr><td>ṭa-varga</td><td><kbd>.ta</kbd> <kbd>.tha</kbd> <kbd>.da</kbd> <kbd>.dha</kbd> <kbd>.na</kbd></td><td class=big>ট&nbsp; ঠ&nbsp; ড&nbsp; ঢ&nbsp; ণ</td></tr>
<tr><td>ta-varga</td><td><kbd>ta</kbd> <kbd>tha</kbd> <kbd>da</kbd> <kbd>dha</kbd> <kbd>na</kbd></td><td class=big>ত&nbsp; থ&nbsp; দ&nbsp; ধ&nbsp; ন</td></tr>
<tr><td>pa-varga</td><td><kbd>pa</kbd> <kbd>pha</kbd> <kbd>ba</kbd> <kbd>bha</kbd> <kbd>ma</kbd></td><td class=big>প&nbsp; ফ&nbsp; ব&nbsp; ভ&nbsp; ম</td></tr>
<tr><td>Semivowels</td><td><kbd>ya</kbd> <kbd>`ya</kbd> <kbd>ra</kbd> <kbd>la</kbd> <kbd>va</kbd></td><td class=big>য&nbsp; য়&nbsp; র&nbsp; ল&nbsp; ব</td></tr>
<tr><td>Sibilants, h</td><td><kbd>`sa</kbd> <kbd>.sa</kbd> <kbd>sa</kbd> <kbd>ha</kbd></td><td class=big>শ&nbsp; ষ&nbsp; স&nbsp; হ</td></tr>
<tr><td>Conjuncts</td><td><kbd>k.sa</kbd> <kbd>j~na</kbd> <kbd>`sra</kbd> <kbd>tra</kbd> <kbd>dya</kbd></td><td class=big>ক্ষ&nbsp; জ্ঞ&nbsp; শ্র&nbsp; ত্র&nbsp; দ্য</td></tr>
<tr><td>Letters with a nukta</td><td><kbd>_ra</kbd> <kbd>_rha</kbd></td><td class=big>ড়&nbsp; ঢ়</td></tr>
<tr><td>Khaṇḍa ta</td><td><kbd>t</kbd> <kbd>tat</kbd> <kbd>utsava</kbd> <kbd>aatmaa</kbd> <kbd>satya</kbd></td><td class=big>ৎ&nbsp; তৎ&nbsp; উৎসব&nbsp; আত্মা&nbsp; সত্য</td></tr>
<tr><td>Two vowels in a row</td><td><kbd>ka+i</kbd> <kbd>kaii</kbd> <kbd>a+u</kbd></td><td class=big>কই&nbsp; কঈ&nbsp; অউ</td></tr>
<tr><td>k and h apart</td><td><kbd>k+ha</kbd></td><td class=big>ক্হ</td></tr>
<tr><td>Digits</td><td><kbd>1</kbd> <kbd>2</kbd> <kbd>3</kbd></td><td class=big>১&nbsp; ২&nbsp; ৩</td></tr>
<tr><td>Latin digits</td><td>right Alt + <kbd>1</kbd> <kbd>2</kbd> <kbd>3</kbd></td><td class=big>1&nbsp; 2&nbsp; 3</td></tr>
<tr><td>Full stop, then a letter</td><td><kbd>.+ta</kbd></td><td class=big>.ত</td></tr>
<tr><td>Quotes</td><td><kbd>''</kbd> <kbd>'''</kbd> <kbd>""</kbd> <kbd>"""</kbd></td><td class=big>‘&nbsp; ’&nbsp; “&nbsp; ”</td></tr>
<tr><td>Dashes</td><td><kbd>--</kbd> <kbd>---</kbd></td><td class=big>–&nbsp; —</td></tr>
</table>
<p><b>Fonts.</b> Use Mantra Svara Bengali, which comes with the package: other Bengali fonts do not have the svara marks. Bengali fonts have no note numbers above the letters, which is why the Bengali keyboard writes the note numbers as raised digits.</p>

<h2>Right Alt: an accent on any letter</h2>
<p>Type the letter, then hold right Alt and press a key. The keys are named as on a Latin keyboard; they are in the same places on the Latin, Russian and Ukrainian keyboards. On a phone these accents have keys of their own: tap <kbd>123</kbd>, then the key above <kbd>abc</kbd>.</p>
<table>
<tr><th>Accent</th><th>Right Alt +</th><th>Accent</th><th>Right Alt +</th></tr>
<tr><td>circumflex (udātta)</td><td><kbd>6</kbd></td><td>caron (anudātta)</td><td><kbd>V</kbd></td></tr>
<tr><td>line above (pracaya)</td><td><kbd>1</kbd></td><td>candrabindu</td><td><kbd>Shift</kbd> + <kbd>C</kbd></td></tr>
<tr><td>acute; double acute</td><td><kbd>/</kbd>; twice</td><td>grave; tilde</td><td><kbd>`</kbd>; <kbd>~</kbd></td></tr>
<tr><td>macron; line below</td><td><kbd>-</kbd>; twice</td><td>breve; breve below</td><td><kbd>U</kbd>; twice</td></tr>
<tr><td>diaeresis; below</td><td><kbd>;</kbd>; twice</td><td>ring; ring below</td><td><kbd>O</kbd>; twice</td></tr>
<tr><td>dot above</td><td><kbd>N</kbd> or <kbd>M</kbd></td><td>dot below</td><td><kbd>.</kbd></td></tr>
<tr><td>cedilla; ogonek</td><td><kbd>,</kbd>; <kbd>(</kbd></td><td>half rings ʿ ʾ</td><td><kbd>9</kbd>; <kbd>0</kbd></td></tr>
</table>
<p>On the Ukrainian keyboard right Alt + U types ґ instead of the breve.</p>
<p>On the Hindi and Bengali keyboards right Alt + a digit types the Latin digit and right Alt + <kbd>\</kbd> the daṇḍa after any letter; there are no accents on right Alt there.</p>

<h2>Example</h2>
<p class="big">ॐ svǎsti nǎ indrô̂ vṛ̌ddhaśra̍vāḥ । svǎsti nâḥ pū̌ṣā vǐśvavê̂dāḥ ।</p>
<p class="keys">Keys: <kbd>OM</kbd> <kbd>sva\sti</kbd> <kbd>na\</kbd> <kbd>indro//</kbd> <kbd>v.r\ddha`sra!vaa.h</kbd> <kbd>|</kbd> <kbd>sva\sti</kbd> <kbd>na/.h</kbd> <kbd>puu\.saa</kbd> <kbd>vi\`svave//daa.h</kbd> <kbd>|</kbd></p>
<p class="big">ॐ сва̌сти на̌ индро̂̂ вр̣̌ддхаш́ра̍ва̄х̣ । сва̌сти на̂х̣ пӯ̌ш̣а̄ ви̌ш́ваве̂̂да̄х̣ ।</p>
<p class="keys">Keys: <kbd>ОМ</kbd> <kbd>сва\сти</kbd> <kbd>на\</kbd> <kbd>индро//</kbd> <kbd>в.р\ддха`шра!ваа.х</kbd> <kbd>\</kbd> <kbd>сва\сти</kbd> <kbd>на/.х</kbd> <kbd>пуу\.шаа</kbd> <kbd>ви\`шваве//даа.х</kbd> <kbd>\</kbd></p>
<p class="big">ॐ сва̌сті на̌ індро̂̂ вр̣̌ддхаш́ра̍ва̄х̣ । сва̌сті на̂х̣ пӯ̌ш̣а̄ ві̌ш́ваве̂̂да̄х̣ ।</p>
<p class="keys">Keys: <kbd>ОМ</kbd> <kbd>сва\сті</kbd> <kbd>на\</kbd> <kbd>індро//</kbd> <kbd>в.р\ддха`шра!ваа.х</kbd> <kbd>\</kbd> <kbd>сва\сті</kbd> <kbd>на/.х</kbd> <kbd>пуу\.шаа</kbd> <kbd>ві\`шваве//даа.х</kbd> <kbd>\</kbd></p>
<p class="big">ॐ स्व̌स्ति न̌ इन्द्रो̂̂ वृ̌द्धश्र̍वाः । स्व̌स्ति नः̂ पू̌षा वि̌श्ववे̂̂दाः ।</p>
<p class="big">ওঁ স্ব̌স্তি ন̌ ইন্দ্রো̂̂ বৃ̌দ্ধশ্র̍বাঃ । স্ব̌স্তি নঃ̂ পূ̌ষা বি̌শ্ববে̂̂দাঃ ।</p>
<p class="keys">Hindi and Bengali keyboards: the same keys as on the Latin keyboard.</p>

<h2>Fonts</h2>
<p>The svaras are ordinary Unicode characters, so the text can be copied, searched and sent. How well the marks stack depends on the font. <b>Gentium Plus</b> and <b>Charis SIL</b> (free, software.sil.org) place all of them correctly. Noto Serif and Noto Sans do too, except for the kampa digits. Many other fonts put double marks side by side. Old fonts with their own encoding, such as Balaram, ScaTimes and ScaGoudy, do not work: they have no svaras or Cyrillic and show ñ as ṣ. The red colour of ॐ and the daṇḍas in mantra books is formatting: set it in your editor.</p>
<p>For Sāma Veda gāna there is the <b>Mantra Svara</b> font (github.com/popovoleksandr/keyman-mantra-svara, folder fonts). It is Gentium Plus that draws a note number above its letter and a line above the letters between ˹ and ˺. In other fonts you see o⁴ and to˹yā˺2i.</p>
<p>The Hindi and Bengali keyboards type the same svara marks as the transliteration, and ordinary Devanagari and Bengali fonts do not have them. So the package comes with two fonts that do, and Keyman installs them with the keyboards: <b>Mantra Svara Devanagari</b> and <b>Mantra Svara Bengali</b>. They are Noto Serif Devanagari and Noto Serif Bengali with the svara marks added. Choose them in your editor for the text in these scripts. In any other font, also in Mantra Svara, which has no Devanagari or Bengali letters, a mark shows as an empty box or lands on its letter in the wrong place. The files are also in the folder fonts of the project. On a phone the app you type in chooses the font. The Keyman app itself uses the fonts of the package, and on iPhone and iPad Keyman offers to install them for the other apps. In an app that uses its own font the marks land in the wrong place.</p>

<p>Author: Oleksandr Popov (Ananta Rāma dāsa)</p>
