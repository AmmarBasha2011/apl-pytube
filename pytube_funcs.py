"""مولّد تلقائياً — مكتبة pytube لـ APL.

تنزيل فيديوهات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytube، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTUBE_FUNCS = {
    "باي_تيوب_بارسير_بارس_فور_كل_وبجيكتس": "pytube.parser.parse_for_all_objects",
    "باي_تيوب_بارسير_بارس_فور_وبجيكت": "pytube.parser.parse_for_object",
    "باي_تيوب_بارسير_بارس_فور_وبجيكت_فروم_ستارتبوينت": "pytube.parser.parse_for_object_from_startpoint",
    "باي_تيوب_بارسير_ثروتلينج_اري_قسّم": "pytube.parser.throttling_array_split",
    "باي_تيوب_بارسير_جد_وبجيكت_فروم_ستارتبوينت": "pytube.parser.find_object_from_startpoint",
    "باي_تيوب_ريكويست_بوست": "pytube.request.post",
    "باي_تيوب_ريكويست_تدفق": "pytube.request.stream",
    "باي_تيوب_ريكويست_تسلسل_تدفق": "pytube.request.seq_stream",
    "باي_تيوب_ريكويست_جلب": "pytube.request.get",
    "باي_تيوب_ريكويست_رأس": "pytube.request.head",
    "باي_تيوب_ستريمس_تدفق": "pytube.streams.Stream",
    "باي_تيوب_ستريمس_تدفق_بارس_كوديكس": "pytube.streams.Stream.parse_codecs",
    "باي_تيوب_ستريمس_تدفق_تدفق_إلى_بوفير": "pytube.streams.Stream.stream_to_buffer",
    "باي_تيوب_ستريمس_تدفق_جلب_ملف_مسار": "pytube.streams.Stream.get_file_path",
    "باي_تيوب_ستريمس_تدفق_دونلود": "pytube.streams.Stream.download",
    "باي_تيوب_ستريمس_تدفق_عند_بروجريس": "pytube.streams.Stream.on_progress",
    "باي_تيوب_ستريمس_تدفق_عند_كومبليت": "pytube.streams.Stream.on_complete",
    "باي_تيوب_ستريمس_تدفق_يكسيستس_عند_مسار": "pytube.streams.Stream.exists_at_path",
    "باي_تيوب_سيفير_اعكس": "pytube.cipher.reverse",
    "باي_تيوب_سيفير_ثروتلينج_اعكس": "pytube.cipher.throttling_reverse",
    "باي_تيوب_سيفير_ثروتلينج_بريبيند": "pytube.cipher.throttling_prepend",
    "باي_تيوب_سيفير_ثروتلينج_بوش": "pytube.cipher.throttling_push",
    "باي_تيوب_سيفير_ثروتلينج_سواب": "pytube.cipher.throttling_swap",
    "باي_تيوب_سيفير_ثروتلينج_سيفير_فونكتيون": "pytube.cipher.throttling_cipher_function",
    "باي_تيوب_سيفير_ثروتلينج_مود_فونك": "pytube.cipher.throttling_mod_func",
    "باي_تيوب_سيفير_ثروتلينج_نيستيد_سبليك": "pytube.cipher.throttling_nested_splice",
    "باي_تيوب_سيفير_ثروتلينج_ونشيفت": "pytube.cipher.throttling_unshift",
    "باي_تيوب_سيفير_جس_سبليك": "pytube.cipher.js_splice",
    "باي_تيوب_سيفير_جلب_ترانسفورم_بلان": "pytube.cipher.get_transform_plan",
    "باي_تيوب_سيفير_جلب_ترانسفورم_طبّق": "pytube.cipher.get_transform_map",
    "باي_تيوب_سيفير_جلب_ترانسفورم_وبجيكت": "pytube.cipher.get_transform_object",
    "باي_تيوب_سيفير_جلب_ثروتلينج_بلان": "pytube.cipher.get_throttling_plan",
    "باي_تيوب_سيفير_جلب_ثروتلينج_فونكتيون_اري": "pytube.cipher.get_throttling_function_array",
    "باي_تيوب_سيفير_جلب_ثروتلينج_فونكتيون_اسم": "pytube.cipher.get_throttling_function_name",
    "باي_تيوب_سيفير_جلب_ثروتلينج_فونكتيون_كود": "pytube.cipher.get_throttling_function_code",
    "باي_تيوب_سيفير_جلب_ينيتيال_فونكتيون_اسم": "pytube.cipher.get_initial_function_name",
    "باي_تيوب_سيفير_سبليك": "pytube.cipher.splice",
    "باي_تيوب_سيفير_سواب": "pytube.cipher.swap",
    "باي_تيوب_سيفير_سيفير": "pytube.cipher.Cipher",
    "باي_تيوب_سيفير_سيفير_بارس_فونكتيون": "pytube.cipher.Cipher.parse_function",
    "باي_تيوب_سيفير_سيفير_جلب_سيجناتور": "pytube.cipher.Cipher.get_signature",
    "باي_تيوب_سيفير_سيفير_كالكولات_ن": "pytube.cipher.Cipher.calculate_n",
    "باي_تيوب_سيفير_طبّق_فونكتيونس": "pytube.cipher.map_functions",
    "باي_تيوب_كابتيونس_كابتيون": "pytube.captions.Caption",
    "باي_تيوب_كابتيونس_كابتيون_جينيرات_سرت_كابتيونس": "pytube.captions.Caption.generate_srt_captions",
    "باي_تيوب_كابتيونس_كابتيون_دونلود": "pytube.captions.Caption.download",
    "باي_تيوب_كابتيونس_كابتيون_عشري_إلى_سرت_وقت_فورمات": "pytube.captions.Caption.float_to_srt_time_format",
    "باي_تيوب_كابتيونس_كابتيون_كسمل_كابتيون_إلى_سرت": "pytube.captions.Caption.xml_caption_to_srt",
    "باي_تيوب_كلي_بويلد_بليباك_ريبورت": "pytube.cli.build_playback_report",
    "باي_تيوب_كلي_دونلود_اوديو": "pytube.cli.download_audio",
    "باي_تيوب_كلي_دونلود_حسب_ريسولوتيون": "pytube.cli.download_by_resolution",
    "باي_تيوب_كلي_دونلود_حسب_يتاج": "pytube.cli.download_by_itag",
    "باي_تيوب_كلي_دونلود_كابتيون": "pytube.cli.download_caption",
    "باي_تيوب_كلي_دونلود_هيغيست_ريسولوتيون_بروجريسيف": "pytube.cli.download_highest_resolution_progressive",
    "باي_تيوب_كلي_ديسبلي_بروجريس_بار": "pytube.cli.display_progress_bar",
    "باي_تيوب_كلي_ديسبلي_ستريمس": "pytube.cli.display_streams",
    "باي_تيوب_كلي_عند_بروجريس": "pytube.cli.on_progress",
    "باي_تيوب_كلي_فمبيج_بروسيس": "pytube.cli.ffmpeg_process",
    "باي_تيوب_كلي_مين": "pytube.cli.main",
    "باي_تيوب_كونتريب_بليليست_بليليست": "pytube.contrib.playlist.Playlist",
    "باي_تيوب_كونتريب_بليليست_بليليست_تريميد": "pytube.contrib.playlist.Playlist.trimmed",
    "باي_تيوب_كونتريب_بليليست_بليليست_فيديوس_جينيراتور": "pytube.contrib.playlist.Playlist.videos_generator",
    "باي_تيوب_كونتريب_بليليست_بليليست_ورل_جينيراتور": "pytube.contrib.playlist.Playlist.url_generator",
    "باي_تيوب_كونتريب_تشانيل_تشانيل": "pytube.contrib.channel.Channel",
    "باي_تيوب_كونتريب_سيرتش_سيرتش": "pytube.contrib.search.Search",
    "باي_تيوب_كونتريب_سيرتش_سيرتش_جلب_التالي_ريسولتس": "pytube.contrib.search.Search.get_next_results",
    "باي_تيوب_كونتريب_سيرتش_سيرتش_فيتش_اند_بارس": "pytube.contrib.search.Search.fetch_and_parse",
    "باي_تيوب_كونتريب_سيرتش_سيرتش_فيتش_كويري": "pytube.contrib.search.Search.fetch_query",
    "باي_تيوب_كويري_تدفق_كويري": "pytube.query.StreamQuery",
    "باي_تيوب_كويري_تدفق_كويري_آخر": "pytube.query.StreamQuery.last",
    "باي_تيوب_كويري_تدفق_كويري_أول": "pytube.query.StreamQuery.first",
    "باي_تيوب_كويري_تدفق_كويري_اسك": "pytube.query.StreamQuery.asc",
    "باي_تيوب_كويري_تدفق_كويري_جلب_اوديو_فقط": "pytube.query.StreamQuery.get_audio_only",
    "باي_تيوب_كويري_تدفق_كويري_جلب_حسب_ريسولوتيون": "pytube.query.StreamQuery.get_by_resolution",
    "باي_تيوب_كويري_تدفق_كويري_جلب_حسب_يتاج": "pytube.query.StreamQuery.get_by_itag",
    "باي_تيوب_كويري_تدفق_كويري_جلب_لويست_ريسولوتيون": "pytube.query.StreamQuery.get_lowest_resolution",
    "باي_تيوب_كويري_تدفق_كويري_جلب_هيغيست_ريسولوتيون": "pytube.query.StreamQuery.get_highest_resolution",
    "باي_تيوب_كويري_تدفق_كويري_ديسك": "pytube.query.StreamQuery.desc",
    "باي_تيوب_كويري_تدفق_كويري_صفّي": "pytube.query.StreamQuery.filter",
    "باي_تيوب_كويري_تدفق_كويري_عدد": "pytube.query.StreamQuery.count",
    "باي_تيوب_كويري_تدفق_كويري_كل": "pytube.query.StreamQuery.all",
    "باي_تيوب_كويري_تدفق_كويري_وتف": "pytube.query.StreamQuery.otf",
    "باي_تيوب_كويري_تدفق_كويري_وردير_حسب": "pytube.query.StreamQuery.order_by",
    "باي_تيوب_كويري_كابتيون_كويري": "pytube.query.CaptionQuery",
    "باي_تيوب_كويري_كابتيون_كويري_جلب_حسب_لانجواج_كود": "pytube.query.CaptionQuery.get_by_language_code",
    "باي_تيوب_كويري_كابتيون_كويري_كل": "pytube.query.CaptionQuery.all",
    "باي_تيوب_مونوستات_مونوستات": "pytube.monostate.Monostate",
    "باي_تيوب_ميتاداتا_ياو_توب_ميتاداتا": "pytube.metadata.YouTubeMetadata",
    "باي_تيوب_هيلبيرس_إنشاء_موك_هتمل_جسون": "pytube.helpers.create_mock_html_json",
    "باي_تيوب_هيلبيرس_تارجيت_ديريكتوري": "pytube.helpers.target_directory",
    "باي_تيوب_هيلبيرس_جينيرات_كل_هتمل_جسون_موكس": "pytube.helpers.generate_all_html_json_mocks",
    "باي_تيوب_هيلبيرس_ديبريكاتيد": "pytube.helpers.deprecated",
    "باي_تيوب_هيلبيرس_ديفيريد_جينيراتور_قائمة": "pytube.helpers.DeferredGeneratorList",
    "باي_تيوب_هيلبيرس_ديفيريد_جينيراتور_قائمة_جينيرات_كل": "pytube.helpers.DeferredGeneratorList.generate_all",
    "باي_تيوب_هيلبيرس_ذاكرة_مؤقتة": "pytube.helpers.cache",
    "باي_تيوب_هيلبيرس_ريجيكس_سيرتش": "pytube.helpers.regex_search",
    "باي_تيوب_هيلبيرس_ساف_فيلينام": "pytube.helpers.safe_filename",
    "باي_تيوب_هيلبيرس_سيتوب_لوجير": "pytube.helpers.setup_logger",
    "باي_تيوب_هيلبيرس_ونيكويفي": "pytube.helpers.uniqueify",
    "باي_تيوب_هيلبيرس_ينستال_بروكسي": "pytube.helpers.install_proxy",
    "باي_تيوب_يتاجس_جلب_فورمات_بروفيل": "pytube.itags.get_format_profile",
    "باي_تيوب_يكستراكت_ابلي_ديسكرامبلير": "pytube.extract.apply_descrambler",
    "باي_تيوب_يكستراكت_ابلي_سيجناتور": "pytube.extract.apply_signature",
    "باي_تيوب_يكستراكت_بليابيليتي_ستاتوس": "pytube.extract.playability_status",
    "باي_تيوب_يكستراكت_بليليست_يد": "pytube.extract.playlist_id",
    "باي_تيوب_يكستراكت_بوبليش_تاريخ": "pytube.extract.publish_date",
    "باي_تيوب_يكستراكت_تشانيل_اسم": "pytube.extract.channel_name",
    "باي_تيوب_يكستراكت_جس_ورل": "pytube.extract.js_url",
    "باي_تيوب_يكستراكت_جلب_يتبلير_إعداد": "pytube.extract.get_ytplayer_config",
    "باي_تيوب_يكستراكت_جلب_يتبلير_جس": "pytube.extract.get_ytplayer_js",
    "باي_تيوب_يكستراكت_جلب_يتكفج": "pytube.extract.get_ytcfg",
    "باي_تيوب_يكستراكت_ريكوردينج_افيلابل": "pytube.extract.recording_available",
    "باي_تيوب_يكستراكت_فيديو_معلومات_ورل": "pytube.extract.video_info_url",
    "باي_تيوب_يكستراكت_فيديو_معلومات_ورل_اج_ريستريكتيد": "pytube.extract.video_info_url_age_restricted",
    "باي_تيوب_يكستراكت_فيديو_يد": "pytube.extract.video_id",
    "باي_تيوب_يكستراكت_ميتاداتا": "pytube.extract.metadata",
    "باي_تيوب_يكستراكت_ميم_نوع_كوديك": "pytube.extract.mime_type_codec",
    "باي_تيوب_يكستراكت_يس_اج_ريستريكتيد": "pytube.extract.is_age_restricted",
    "باي_تيوب_يكستراكت_يس_بريفات": "pytube.extract.is_private",
    "باي_تيوب_يكستراكت_ينيتيال_بلير_ريسبونس": "pytube.extract.initial_player_response",
    "باي_تيوب_يكستراكت_ينيتيال_بيانات": "pytube.extract.initial_data",
    "باي_تيوب_يكسيبتيونس_HTML_بارس_خطأ": "pytube.exceptions.HTMLParseError",
    "باي_تيوب_يكسيبتيونس_أقصى_ريتريس_يكسيديد": "pytube.exceptions.MaxRetriesExceeded",
    "باي_تيوب_يكسيبتيونس_اج_ريستريكتيد_خطأ": "pytube.exceptions.AgeRestrictedError",
    "باي_تيوب_يكسيبتيونس_بيتوب_خطأ": "pytube.exceptions.PytubeError",
    "باي_تيوب_يكسيبتيونس_ريجيكس_طابق_خطأ": "pytube.exceptions.RegexMatchError",
    "باي_تيوب_يكسيبتيونس_ريكوردينج_ونافيلابل": "pytube.exceptions.RecordingUnavailable",
    "باي_تيوب_يكسيبتيونس_فيديو_بريفات": "pytube.exceptions.VideoPrivate",
    "باي_تيوب_يكسيبتيونس_فيديو_ريجيون_بلوكيد": "pytube.exceptions.VideoRegionBlocked",
    "باي_تيوب_يكسيبتيونس_فيديو_ونافيلابل": "pytube.exceptions.VideoUnavailable",
    "باي_تيوب_يكسيبتيونس_ليف_تدفق_خطأ": "pytube.exceptions.LiveStreamError",
    "باي_تيوب_يكسيبتيونس_ميمبيرس_فقط": "pytube.exceptions.MembersOnly",
    "باي_تيوب_يكسيبتيونس_يكستراكت_خطأ": "pytube.exceptions.ExtractError",
    "باي_تيوب_ينيرتوب_ينير_توب": "pytube.innertube.InnerTube",
    "باي_تيوب_ينيرتوب_ينير_توب_إعداد": "pytube.innertube.InnerTube.config",
    "باي_تيوب_ينيرتوب_ينير_توب_التالي": "pytube.innertube.InnerTube.next",
    "باي_تيوب_ينيرتوب_ينير_توب_بروس": "pytube.innertube.InnerTube.browse",
    "باي_تيوب_ينيرتوب_ينير_توب_بلير": "pytube.innertube.InnerTube.player",
    "باي_تيوب_ينيرتوب_ينير_توب_جلب_ترانسكريبت": "pytube.innertube.InnerTube.get_transcript",
    "باي_تيوب_ينيرتوب_ينير_توب_جويد": "pytube.innertube.InnerTube.guide",
    "باي_تيوب_ينيرتوب_ينير_توب_ذاكرة_مؤقتة_توكينس": "pytube.innertube.InnerTube.cache_tokens",
    "باي_تيوب_ينيرتوب_ينير_توب_ريفريش_بيرير_توكين": "pytube.innertube.InnerTube.refresh_bearer_token",
    "باي_تيوب_ينيرتوب_ينير_توب_سيرتش": "pytube.innertube.InnerTube.search",
    "باي_تيوب_ينيرتوب_ينير_توب_فيتش_بيرير_توكين": "pytube.innertube.InnerTube.fetch_bearer_token",
    "باي_تيوب_ينيرتوب_ينير_توب_فيريفي_اج": "pytube.innertube.InnerTube.verify_age",
}

PYTUBE_CONSTS = {
}

IMPORT_MODULES = ['pytube', 'pytube.captions', 'pytube.cipher', 'pytube.cli', 'pytube.contrib.channel', 'pytube.contrib.playlist', 'pytube.contrib.search', 'pytube.exceptions', 'pytube.extract', 'pytube.helpers', 'pytube.innertube', 'pytube.itags', 'pytube.metadata', 'pytube.monostate', 'pytube.parser', 'pytube.query', 'pytube.request', 'pytube.streams']
IMPORT_CHECK = r"(?<![\w.])(?:pytube)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTUBE_HELP = [
    "# pytube - تنزيل فيديوهات",
]

_PYTUBE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytube_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTUBE_CONSTS:
        return PYTUBE_CONSTS[word]
    if word in PYTUBE_FUNCS:
        return PYTUBE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTUBE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTUBE_TOKEN.sub(_pytube_replace, text)
