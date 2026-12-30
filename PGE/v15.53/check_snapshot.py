"""Check the 410 public tables in this v15.53 folder. Python 3.10+, no network.
Snapshot checks validate the extract and declared relationships. They cannot
authenticate the underlying submissions. Compare the register with e-GP.
"""
from pathlib import Path
from collections import Counter,defaultdict
import csv,hashlib,datetime,re,json
here=Path(__file__).resolve().parent
def verify(b,label):
    if not b:raise ValueError(label)
def sha(a):return hashlib.sha256(a).hexdigest()
content_hashes={
    "account_checks": "1157b5a149ab763ec3d9f68959abf1ec59a12ab0c02f11e3f780165f900e4370",
    "agency_parts": "fdd728c292853cd1dd087b2cfc5a0147c0c325d3e400a40d792851ab99edf474",
    "agency_scan": "ab99ebed4d4883943d2e3edb3b7e901408ef159ea6f684eada58d6f71b2b4f87",
    "agreement40": "1df3ec030e4e2d5293d4f953d8756d51bcae0438ada3375f19f9593a4f85b204",
    "agreement41": "43851e90adfb3d736bb032122fc08f94a9fd82c41cbd891ad870a820c54ceec2",
    "agreements": "998e7d268066d2699246d5cd4263eb1376bed2ee7e205cf246b6c0a742b89767",
    "alignment48": "9f6bb67544d974c72a06f152f4cff1ff35aa046a438a47bcbfe53c52c3aab39d",
    "amount_assets33": "8a3ca0001ae58c83e05748762c3bd1a97795508795ad84e3922b40fe6aab5302",
    "amount_bounds": "d9d07703386b7fa3d9304ac8ffdf705c777c4e82d29ccd39eba694b11f68f5a2",
    "amount_choices": "749aecca0d74014874c3aa21580d4299521121bbc6c20e44abec5d993e297449",
    "amount_contracts32": "2ae54c038a46d867ab2777e63584ef167c6746663216a43bd3b7f1a33995e829",
    "amount_contracts33": "6f20a46ed1eab64d61a3cde99dba4cec525264c1563028aa4528dfb8e86d00fe",
    "amount_depreciation34": "17ba5657355fdd86feaead40ca5a66e34dd3a04950e6705f7601dc6aa7e16588",
    "amount_ledger32": "53e33ee3edc6b0e2dfe50b5f353610de61b31742acf4e6790cbbf1f08db891cd",
    "amount_omissions": "d91fdcc0c5f07b080a310ad5c2c97ec4bb582a9bca78807cb7498a4433fb8b32",
    "amount_parts46": "867a5d9fdcf9b9de2108715f7e835eda932b7cb8121b2060e9cb6623cba2d56f",
    "amount_relaxation": "b1252599f0ccd5f73e20854e01c74561ee427aec2ae3999148fe80ec6720a749",
    "amount_replay": "d9941050a3c74a087a37e1866c3fa367f10fd5fdeda30fa8f3c6c6f79245fcfc",
    "amount_sources31": "3a1cd31e666de353731d662efd611053ad7616b1c82de5f66378429528e68712",
    "amount_sources32": "ce0fa1343e473c299f69b7efe6a0a78f2fc3b81d37497d15b6eb265a13806c5d",
    "amount_sources33": "42a62352910e00f2aff0f74d643a1cb0999722ba834ab8cda3b3c267f472ca6e",
    "amount_sources34": "404f0ccc73263695f743c86382b62cee501dc16b6957f7bdd5a27cee697a425a",
    "amount_stocks": "7e86bd631ad1e7538c12837dbb02cf15e5e91f8d01750a2c70c0ad92b9ded42b",
    "amount_subsets": "67f6acf8bd1a7ab039ab7ca8ca16add3f3304b90d25b51897b649b1af9250fa3",
    "amount_tests31": "7de5fb15eebf516d4ffb66cd097a867a0d36d330ee7e40eb7de4a4fc1a81bcf6",
    "amount_tests32": "aed42a396cbd01f1794ed1212e0c25cd4912d8d41b3130a554f6a1da5ecbc619",
    "amount_tests33": "c087fe057fb0601ed626ebd369209348aec7424b42604e3999734f1dfd51d39a",
    "amount_timing": "bbf8a2696a657f998fee0b37681bfdafffda6dea677530d28884c44571799328",
    "amount_timing34": "6a2596189156413e4d13ea0acba46bfdb0036c31b1c3b328c1b765d8fede386c",
    "amount_witnesses": "c86edfd06d38bc222401c8df535bd1c6c89db48dd145b32e5b3cda0e7cbcf1f1",
    "annual": "5dfa32bc472348206004cb34642ff93a2742b084bc9295f2415c88a2af71aa54",
    "annual_lines": "5009d961aa4ff4044ed43b7dcc3e29ed359c8aea3b162d9eb30758e23d90e2d6",
    "annual_parts": "1921a8961bb79ddae4793303692d43902bdbbc1a3a6b12a5df01420aa3f3ee96",
    "april31": "3ab7d3c53d9d878487c02ec2da009594444fd69d949bed83bf68824252a0d505",
    "archive_checks": "e8d4821b8127014e8c461dbdeacf371333ac6420b8d2b831af009e12a86793d3",
    "archive_coverage": "03998900347e844139b37f44ce3aa3599f4998aa898386360208a5cac0f8dc41",
    "archive_files40": "8f530a025f7df317338f64832c91a2b316db49381ebd84d0c6cd396278374db3",
    "archive_files41": "a7619c0b57c5ae1f67080ea368a87311af9e0e0061739dca21c97ae56d863661",
    "archive_flow40": "04a6eb4c2d578833fbf3622097a0a36c82f96346004dd1851578039207c70901",
    "archive_scope41": "75e26ece6c0e4148af59c77de48acfa59a08887eb08c94b200989f0d5006f21e",
    "archived_roles": "86f4f42a528f3cba065a8408a87e37f6d1d0968d2016201d3338404562f64e23",
    "archived_slots": "e1dc960861ef634ca1bb42e3ac5ba0a98c50761bad6d946d2544f3200f5cbfdb",
    "arithmetic50": "5e8ed0a73cfd0f6ebe304334582819a17608ab83b9ef0bd874634119db9b1958",
    "attachment_checks": "8d32c85afab4de54c33825f856ac4cf726b2ea4a38c15000d66ca5e84435eeda",
    "award_notes30": "279deb700224525b7976870cef5c1ae72ca1b62d5bbb3bb828097a718cf4b776",
    "award_rows": "cfd5782fd883995da448e18a9dc1712875bf987522e06554cca703a2a0c578a9",
    "bands51": "7ec9e4f93c04f6d99007fcbba1b34da00b7b794c7c0b03dc443aa829f54d8f22",
    "basis52": "2b086474f533d82f69dbe6a8aeceb9e57cca75c781e9225284f47fa79dc7578c",
    "basis_sources": "8f58506f2ef8212fa492e74fdbff52f180596a60939ddb33e5a15fe028163157",
    "benchmark": "f79c79e0e399c8aa4804352cbdf2e3f6dece18baa510c89a94841a57258d8b99",
    "bids": "21d8cd094e63f9b603867f5386f541b5199b81a95e65d68b46bc3d8ce425f22e",
    "bins46": "f5a43a516b829a94583f5977938f0f09591e2b42346989a5559386295a91ff8d",
    "blocks50": "22d58b3280c62aee383405c458c52e4bd333f009ce570835a7af54941610898d",
    "book_checks37": "ff277af7f244d70e8094efd7530ca30c7a37c9f9605d91594b8bf1247cd9f898",
    "book_lines37": "8fca2f6a4cf5303356343b8f81967e1de05a03a33ac02565650716a46b4cfc05",
    "book_sources37": "06af8d3a45508b8e38e3b175aa941b88824d7378cfc522b5e69981fd87c18af3",
    "boundary_paths": "d32e6826a36ec7b87e7ea359d1125c7b06c24577b3de8b9d857e70c9d4886a3e",
    "boundary_tests": "e74db1c7e6624e4ea3778f39dad947bf370461a25ea195dcd0d3969bc1945d7a",
    "bounds44": "cb1ede15a2066810652175bff82e886a596654e9b278a020cd8a67507c9892a7",
    "bounds48": "066d4df4aa32910338559fc7a68d515c68fd05b3b8a7c2ce8e6d3ab161fbe733",
    "branches49": "7e698bb4e9886852ee358d2cfa8260b15c53e7cdc76b12ad4fc9b98600242269",
    "bridge_checks38": "f91797725e2d96e896c2352f89cb7acbcece68158827256d64027431093ef557",
    "budget_paths37": "65de82f2ecf36a0a1ac63741a3feb89196ab543a658097d6aa34e31bd0a57c25",
    "buyer_files28": "109af99e8c61917fa3f9bc144fe29ffae003478856b1000a8e66177fa3501678",
    "buyer_files29": "ad5845bfccd710b3d477e2d6e52d60e3e57cfa79c2513dfd49eaaa3aa8fc0e82",
    "buyer_files30": "d8186a9cf024938f6e1e5ba665e9530341fc0747c572e946a4a8b4cd0d8e54ec",
    "buyer_pairs": "32dd89ce0889ea3bc63c8203e3c042c1da0fb29ffff83d33b0383420ca3f30b7",
    "buyer_review": "65a0d957d4a865a0f39943877129af2253238019f9f266f8ed5a9b34acc0918f",
    "buyer_scope28": "bfc41094722606326e17a7ff6c2eb24702e7892464716f4c29db5b9d5d7f4d53",
    "buyer_sources": "47ca6160a89871dce95f2b4c38b3e4a14034bf7d37b14d83ecf1fc5b38ba79b6",
    "buyer_sources32": "fbc6435c8489a47e5dad47144994c16297e0e96f4b7b38f8d9dc2c1079b8cbf7",
    "calendar31": "307f4ee8f051bf0c0ad3a6ae9ff832380f94a45295d1600b142e8a2a15984e10",
    "calendar_windows": "388dbe6996bd2f53e12f9cb001be5596712f9a2fdd29e1ea06e8c7064076fe73",
    "candidate_checks": "6079f5d702c125a4a007048e3bbbda217a8c0aa839c8d6accd82014f126cbe6f",
    "candidate_prices": "6309511d95b2412e6f8d420ceab7c1ff79b24c920f4e8a60f16f5fe4f157daf0",
    "candidates45": "ab14d738cd6477afb8229cfd9885dfa3181fc488a22212d0c685a276fddd9810",
    "carryover28": "83369cfe8445e9a279f998254c7ae0e20c4fd5421ab13f1bb5d8ae82a6f4f848",
    "case_checks42": "e402c64a11cf54585783b739a79d8b091123a1fe26ed3f94bf9b8c0ed792c340",
    "case_prices42": "02a488815004f7d13fbbb4a42d8a728926ed9977a4ffa071dd86dbb170f332f3",
    "case_refresh": "0dd13dfa9be8cb2570ccc10e69415da7fa3edc5c0f2b285d0fd0f327d0d6f1e3",
    "case_refs44": "d71a420159880411f4c09baf720142e836593e37d77540ab2be16ef5a8e33804",
    "case_sources33": "ff2ada2679d6370539c7562304dd60b362179b70dc820eb98ba22e7d42c5995f",
    "case_watch34": "9e4590b880d47fede6a5bb6eec2bd8ebd74b231f423d8ba7d66e18eaee7aca0e",
    "case_watch35": "5a348ee51f655c11579f6ad6bc16bb965ef42900042f2b4a22a828c1913c6899",
    "case_watch36": "b9fe57f029ad7fb9064dc508e3f26a087302a5a2590c549a418b2f56030f768f",
    "case_watch37": "870c99c73725936ce6da4534f42e157761e90098d2a4bf2147e80f8d680ef9cf",
    "case_watch38": "c11fddfbc9e4920ad3a9e48f3a89e6a7895e612e78846a20d1244c75eebca7b9",
    "case_watch39": "5d7bbebdba918e0519e0b501f27b26cad850f4ba17cfcedfa4d6aa1cf17b83c1",
    "case_watch40": "7ab630d06255e3f10662b2a8c676e1a150755eb62045e93aeba0250fe49cf11d",
    "case_watch41": "f36b6362e6d8b113437e6e1ff725da2ea7a7497802c8cdd83dd36f801a06f26c",
    "case_watch42": "b4ec89b03b213231a0753b235724e8bdfd400ae66ee899ff03d57aa6ae1f96f5",
    "case_watch44": "870c4dbdb59e0f70d9d9579aec6556bc8a3cf55941f9ac6538abad131a61980e",
    "case_watch45": "0d0b4e6b55ce5ca95528f1341cdabb0981acd5d55b8d3baad0d23c92481d1b80",
    "case_watch46": "5fd4f789a8371264e013b30efc4c7f1d231edb4de79e97df47e40f6c48d19fbf",
    "case_watch47": "93beb97be4e34112916d5d1bdfa184b61d35ace1780699d8e5af56574e188793",
    "case_watch48": "14d48f249129376189a546ce972eb61643a1db231a466995877913b501449c36",
    "case_watch49": "3c8f20e00cf63978a497e0459382f723b3193f0fa4d1d482e7e305eb6a0a9d77",
    "case_watch50": "1aca39e911e2dafaeef1a58ae5243b07087b2d57cae57da0a2ff919de7227e88",
    "case_watch51": "95f3718e916f1e420ee7615465f5992690436998dd2bdb3ddb220f2738a64dda",
    "case_watch52": "d0084aebae59fb00a2ec1f2068291f5bc62c244fec72d266821739e3ec7dbac1",
    "case_watch53": "4f6b24c0e30461b22bcfb6041dd3021abf4f64f14f33af0377bd9a17e73390a1",
    "cases45": "ef9056094d0cb87b988d132ad66776f646e2d1ecc819d1eb2e285aed6d94699e",
    "cases47": "e8402ba7271cfc475993ea9c5c5243965ed727256ed29f3a01148b5c7138b8f4",
    "cases48": "e89f05aba28aef6136a3ecd33b4991ce6bee9f90eaef637763773acc8bee6161",
    "change_counts42": "60271c9f07abe08bee7006c675282d02e43ac1bd0e0ee9a7fb522eb3206f2348",
    "change_sources42": "9cde61d149b61a33e5d8c8fa1728e2e54f22c522bd67563bd22801d75bf97a5c",
    "changes41": "1fcaea735f2f5f983eef2b91592f27283462b532fd635d4faca894043f123971",
    "checks46": "04e6ba7014cf1cdb60cda4a791528d84789dda27b6d7538b0f4a4d76ee909cec",
    "checks52": "35596052f823841bed4e52ef50d8dbda94f1a9b421d945751b27028dafbc7994",
    "clearing_flows": "a4c5bf229c76eea696e9f6e9030f35057bb7b7cd543de7569d0f53dfdf8fb7b2",
    "clearing_inputs": "a3f695451770f8468496ae23b541d1af5dd4ed9014b8ab705d67cfefe97495d8",
    "cohorts48": "c9e83f2338d1590711195405b22169a6067dc351a7512fe758f5ebe23d02b1df",
    "collector_checks": "b7873dafe3287e4106f939449ad68a043ca7c0cf388eb1ac81f4a0a42cffce53",
    "comparison45": "49ceb417c6ed040c9eadded9e030392eee717190b3613184f90d5c4a67a2a290",
    "comparison_sets": "776ceeefcdbe6ddc76e213039e13aa5e7c1d260bad7bef83d8b92fd909038d5e",
    "comparison_tests30": "06e95ee55ab6385b86a3db92f5238707e9221124a24ed636091ef82df1c2059f",
    "conflicts": "653f9754aa88b5dac343db0f75328bd492af10d0850cea3ab0d052cdfa428883",
    "construction_files": "8259846df48c9c82d2329e7654b1b013b5a746fb2da5ceee562f678cabcfb734",
    "context": "81903e866525dcdc12f6dc73327c92d8165d045d1a02bc259c45d5a1ef489a4b",
    "contract_fields": "4aa0a88806fa73ea6dcf6c1f3d5dce5890cc460d8db867a6faca97f5a2ca3269",
    "contract_lines30": "f631b1a85ba6d2404c4b1346464fd6f3445e294412a5d40eaf9059e542ca3bc7",
    "contract_prices38": "d50a86f6c3b660432fe721eec89433ca2a0b18137a31caa506d5ebf7962a3b5d",
    "contract_sources38": "103cee4312ab52a09cbe874a34c55ee27ef376b9baf1feae7ee8954b5b26fe9b",
    "controls53": "1516b3d02558765394bfc97d53af68d76cd90be78641c996e1ff41469e5147ac",
    "cost_bids": "03b4da9a1a6df6e23a74a2c5989dd079f646befe411866aefe6ebeb2cfb92f82",
    "counter50": "193826543f5632e021f86d254560c58b82b360edec3abc9ccb3a2854c7afa27f",
    "credit_share": "4f54907da1a188ec37730a3c67c691b9781b0a848fbca2f079a51963e0d59e4f",
    "date_audit": "47b87a297eef290d9d040285fc2574500b1ee040511f02254cafd5dede58cd93",
    "date_checks": "0be0f5432ee10407ebfc052147820de56aa623b135018ab38f42a7ca0eabfc02",
    "date_fields": "4f9c877809a7a0c5dc1198d2d17345c287ec6768c9d9496f6e8c3c023d07600f",
    "date_pairs": "d90bed26253cb5bd0838adab0fae044908b3af485cdad54531d7924c6bfec190",
    "date_rules": "6268552c00d247757e54d1f40f2fbb7155b11035aabba875f99c2a2d948f23ce",
    "deduction_tests": "1a8d7d4df270ee250cf6183bee0b17bd23aa89c08ba872c62c2e5e1efee062d6",
    "deduction_windows": "8b3e39bc966925c888f4c98906311c20da9c1d0c410f57e4a1ca72c5b8b99c44",
    "deposits36": "2acafc818e1cfe0b341bd82881bf12e9fc5a295f650a62209dcccf45e23e22f7",
    "direction_checks": "2bc4aa643087142d5e63905c94489aeed131fb4c3706e8ed2d96d69f1aae612b",
    "display_groups": "4cc4b4a7882a174bfb7b35925324840e0a418e51a29c49ae3a09129b923afe70",
    "document_checks": "2db0c2189de66d4aabda5dde4c1b88c7227dfbda9f0c377dc1fb69f5b6e6feb9",
    "document_times": "826ada7240162d891d778857aa4afa01c9e6e9965aa0610b04658a8abebd7818",
    "document_views29": "4be6138e59f77e42fdeb693a40c376b70bb796695d8d8d975b98c79a9c8225d8",
    "drafts": "7de48a35e1ba9182941dcb1581b5dea8b8dc5fbb767c5f7ee29627057da445b3",
    "ebid_terms29": "5a7d3ac852c9b0fe2e984ac2b896d87300ee7b72e38a25762aa4ec5b926cc2b5",
    "equipment_sets32": "c6c1b6d94f6761ab8ff8b5e1b90daecfc83a7197c7d2a9cf561ca1b275079cfc",
    "estimate_lines": "ced3259632fb6d01fc5e6aeb3c7c30632b56e3249e29df1a74422e079cbf1132",
    "event_routes": "07929815570baf986ec56a9db6537c615f6d568bb3f302042bc7ef7e64390305",
    "excise_notices": "822c5f067f5956f9da0dde8f6b9fef090cb04405cee680bacd6a3632de92fbd9",
    "field_audit": "95e0570128fc804bde11c1e3f06b1bcf8d4f928d9b080b13b2f5fef08f6ef961",
    "filing_alignment": "66ea1bdacecbc9ad52ed297269811473d87a8e53fce70fe8b047fc14c273c408",
    "filing_bounds": "9d01541d948127989dfe9ad8fc07ad75ae9cefe067fed7b8c38f83b3e09f96f3",
    "filing_cases34": "6e4f496c8e5afcf65c4f5abcc673ad98b36843c3a917832c887bc3bcc80a73da",
    "filing_cells29": "3aaacdecfa8d4b3e52cd8a89f5ed080a684031b0acbade41a099e130b5c0a5ee",
    "filing_controls": "1123414a60317406394155d08dea5398f04aa3431409670b626a426595f673e9",
    "filing_controls26": "9686608cb5460284211095bcefecbb5d29b75a1227fb0010f96f71013603322b",
    "filing_controls33": "98aafebe0af785a9844ec707ec66468531010c170ae12fa141bda62598550ab4",
    "filing_counts34": "205e3a7a1bdc004180eef4323422cde7f4aa3604304954e30302fbbb31137805",
    "filing_events35": "d978787ee07bfed2e04cc56bcaf6a58b490e4eb0e64f0c990aabe1a1921923f3",
    "filing_evidence30": "b9590ed6f5f9f9b0cec3bf48b935805dc84d99cb0383c9d566c6bb108638775b",
    "filing_evidence36": "061d79d7de1411fae4d46f1d03ddff6a705c7118b6ea5416009ea506083eaa1e",
    "filing_evidence37": "8445a8196dee82e696fe3863d3a8d9925b3f243ecb2d3b42ad39aa24e2303fea",
    "filing_evidence38": "2978e33018d710e9dd25366faad74e8e2f6a09a333c1d05983d8a71104471546",
    "filing_evidence39": "d58a4eb1f5fb7aa5fe9015b3a56a4b3431f992314ef2d5023588df88df931bfd",
    "filing_evidence40": "237ceb8bae9c715a98f13e79c0dc832b489cdc21abbe938da62b87cd5231501f",
    "filing_evidence41": "acb4af32bd8108c5313ae5cae7a7e9be9c849f8ab20e54f75aa1216453d670cd",
    "filing_evidence42": "d2becf905361334e66afb8ffa16846b57a258a3c619a6577774c3564aab50dde",
    "filing_evidence44": "c50e490034cedac0d2814796720e6885cd4f4d4a96c7c165a4f3a64824593371",
    "filing_evidence45": "215d58b744376858474533f4e7ab46421fc4ed1a3703f69207ca9fbcfccdc61b",
    "filing_evidence46": "11a2208f45c0e04ace4362c8951f99af508d9f458dd2ec189d8052c9f1e8288c",
    "filing_evidence47": "f039c0e2ad5e723b3b1f874880ed359d4c0cb397321ec2e4744a12d64d28070b",
    "filing_evidence48": "03bc7e73597568dcd0877661f679cc5e0d81e9d0cda337dc6d5a7cb8bf9aa99d",
    "filing_evidence49": "83184d78adca84917d50330528b08c1b5ec760de7f93c9d7a31656405826c9a1",
    "filing_evidence50": "e60ecf355c0d26db41bb5b500e2981c2fbd641a0feb55d1203344083eae3bc60",
    "filing_evidence51": "8a36466915b1d542792fc7bf709f645780c92229094aeca943807b91165ccc84",
    "filing_evidence52": "299d102fe460f40accadfd192020edebbad9647c9d589887cf07a68a3d58ba42",
    "filing_evidence53": "748470aa25a2d392c65d433c4039f7eb621aabac0ac5bfc92af239bec5c98620",
    "filing_examples29": "2ef4fba207013743406266a9ff45118f8667311c6e7ff3b4a706688d11838956",
    "filing_examples34": "0a7547502061cb0fa6f81034c79f78e93ac75223ac641f7ce7c70645e851dbe2",
    "filing_fields28": "f92f2a1f76dfa18a78e600db28a75231546942b5320ee012758b2ca762f567cc",
    "filing_files27": "4ebcfc6bc499cb5eaa5590d8d77a06d7871c76c705c01fe3ed1cd5d0f5dce440",
    "filing_forms33": "1c17d611c7c59db92eca3111721ffebfa9d837c66a54d9824e84ed5f7106cd21",
    "filing_groups27": "2c5589049156dfafb8e7e28360de290c5113b35bfcea40059d742741be9f4e71",
    "filing_groups32": "7755d969b16dcd6fa3eb79a17a9027deadde0872e6097c6ed5b1ec610e912ed8",
    "filing_guides": "5bd38372877e5046ba9c0ceba1f59cb8544b4b236d7f570b7e8c897c9e2df581",
    "filing_guides35": "93f6e7893b71eac26a3a458dd9a2efe2a53298602b0ba0e85c914ed6e961706b",
    "filing_links31": "95f87a27c84e23efb3e4e1ae6fc58700dbf0fe5eddf9fea2ca5e526749f5a80e",
    "filing_lookup33": "48868da44ad69a96413d90d8429d2225e1e105840b525fe3bf6e473a340506cb",
    "filing_matches27": "62609aa1c209250f75b4bfb7feeae558fd9b17c70e5eca6f1cf4a78303945b2f",
    "filing_pairs27": "1f4a32e370ce55daa2d4667aa7da87165a00ea8890deaa0fdcf9af23d98ea761",
    "filing_panels32": "48f309ecb41334ea4bece6a1c4972cf32fb3d1c449c4354eef9049a74fe5b7ec",
    "filing_repeats32": "2cbb96687858936c7519e5ce5492bbeb1d1cbf1d6ee58620bda7fc4835784485",
    "filing_replay": "618e27c230416860585cd406a28df8c3e302f5ffb7d8e4a85c8d3ae62f49b104",
    "filing_shapes28": "614207c281e5b03fab880fbae5d93f68c69271dfcd2a95f1ddcb47e244fde52c",
    "filing_sources": "a68776c55c5c1f788ac797aada80aa3719804f5326ce7aac69423e1698ae1622",
    "filing_sources30": "cc45825e41660c6a266e5d1f67fb5b56a0fde116ef5c456046a9212f36e9b958",
    "filing_sources31": "b9ad60119e809562114c40d1bae1f6d3e9c3bc52557aab4a620c10ea54331864",
    "filing_sources32": "a1f21f14baf2a4eeed380d4c4390c1e81c8e718058284d42f307c5aa9572c30d",
    "filing_sources33": "dbd7280b48cb2688c02a5d5b03b528062a14f8afd55d8138effee9a7096d75b8",
    "filing_sources34": "a7d2b959b341e25270fdddde9478ae86875ef74a40bdc7bde89d53e9694ed4d0",
    "filing_sources36": "0867d5b4957d5d3eeac034c67f0078fdad4d40e36e92b0f6ae2b5fff9089cd95",
    "filing_sources37": "48238b919abffc7a38d64a0b9438d20474956902d96dcbd0fe5df00c84259582",
    "filing_sources38": "13ab96977c2c75c091a23efd7c078f5975376fb24388f75a6622db393a37208e",
    "filing_sources39": "f1f4f71e266b3054274f2a23e9c2bd242238c37ebf454c933f6f471d794c8db2",
    "filing_sources40": "dbd0ff8babbbf18fe903c1873d3c2be0745f072f22759f2c84186a0bb8bda7c7",
    "filing_sources41": "6c738a4e4b3bc840784ae72d133943839544dcb2c686a0e267664094abfb2b94",
    "filing_sources42": "894b1b2370d1bd7dcac547e7c1e2d11041971f722e87aba270b0076e4a396a9a",
    "filing_sources44": "afa219cb43820a1a41b21b4651ca600eb31d3d8cccef3a553262c4f305f7d12f",
    "filing_sources45": "4df0a7a09a6c82734648365eda795b1d2e6a931c5e636f666438c46ef2eb9cbc",
    "filing_sources46": "f89032c1a83110e20f0ecccf254e330f6e4006390cef892d9178b0d65d26e3b7",
    "filing_sources47": "9114cc71afb18b6c002b45dd6f7f83ba062a389d2328077e61d6d90a10dd58ef",
    "filing_sources48": "0268139b6bda3fabb59413252b9510e4f28f1142db52d2a828d9a150c6f88ba0",
    "filing_sources49": "c7a8a0c9c72e3d7782cc9f685f1286030c74538fbe01566ab5a1615958436df6",
    "filing_sources50": "c38ffdc41950db8e5ae8d104cea447c48b3aa3452fdb1c5e757f59d24745814e",
    "filing_sources51": "b1636c6a4e9f897cf04e96927dc4e291cd1b2d4c101f367b7a65a1c576df92dd",
    "filing_sources52": "609a3969ef46a9a4f581d2ca26f9f5b2570a40c44c81db3910ecdc00055adb34",
    "filing_sources53": "7fc19b538d5dfb22649db6c74574f0798cdc245b2efa8dbcd1d24b297216c556",
    "filing_tests28": "4c0f22fe288281526f83ffabd3b632985a286f51d85bb3bafd774e474754dda8",
    "filing_tests29": "0235fc75bbbb251fa6e4c73663f38585d9acce57a8697291065283f0f30b43e6",
    "filing_tests30": "4708fa04a320dcaff975647d359ed115cef89fcfcb8d9bc65349932e5cda2144",
    "filing_tests35": "1f046dfe861802b82b4eca66dad4dcd3f0f742f0d242cb5ce9290872f6e9c7d7",
    "filing_tests36": "64eb5c5dd41c38812aafd5cd09215c01f859dca9d086c5c8ea9390a635873af1",
    "filing_tests37": "34c90a62583a666c537f494ce69e6453c6217bed476da26389ce43e1e33133b2",
    "filing_tests38": "d8548900d13a1aacb455fda0f93ee8d3f10abb957b08936cc2a20ac0f94abeab",
    "filing_tests39": "bbc8f049af55a6f889e517abc5f23d661e0a37b4f9fb2917a182ec887e5bf8f0",
    "filing_tests40": "bc5ad519d23fba0dde221d07a163356bb6933210edd084839eb189650eaa7af9",
    "filing_tests41": "61a8abe5cc6439edef378590c4e2f4753006c51a59ffacd9a34e3cdab5fb02e1",
    "filing_tests42": "c890e4b71dc4757e439a23885f7523db45cd95ce79d9593c0a625bd8d369a3d7",
    "filing_tests44": "b7b8cdad6c6515195fbca702d592c74de853b002195263580aef3033a7877479",
    "filing_tests45": "4282c82a0029406ecbd852ba582e0e25bc8e26d2bedd8670a6cb98ef747957c7",
    "filing_tests46": "874718705c29606e7de29b53c1a8c200fe7f5bdf08c595ec1783d2ce144bcd0a",
    "filing_tests47": "33e7efa1dff0146b6493f3ea24cd9090280bfb89018f3ddce0ca4bfb0e9a1337",
    "filing_tests48": "3cbcf50d2c76a6c32621b065ce53346864fb237f01db495e93e24ae7184b40cf",
    "filing_tests49": "b3b5ffabf3348acc6345fef7a3149c4ef6ebb1615d1950d121885ab2ca5e1eb8",
    "filing_tests50": "e590f4c9db3fd22efc9113daee8ce3cde7c3caf7f5244aca27a1e5bf72dc54ad",
    "filing_tests51": "642d4635ef25a1f891d959e262b16b569a8e385a8cd378463d70f2b9c890b5a9",
    "filing_tests52": "4bb3bf39651578045020767e5fd81eaa5b5bf86bdf471a343893557e90aaa37b",
    "filing_tests53": "64cf006a260fc917a0f0f30507ca7c5967ce26b0f70d7f229a5213be50460df4",
    "filing_types31": "1ed229be6502f696e4727c0780e9cc2c5092b447fb071ed697d881559a1bf774",
    "filing_views": "eb801acc22925461fc487ce4bfbdb21b828908ddda7614aaaba246794672fe3e",
    "finance_sources36": "8ef0bf8a6fbe423289e6fb6ee5952e00ad4ec919a89be21b086839046be59754",
    "fine_controls29": "c2e7ea37577a314287c91051d22a2f093e66d73a53a6fdd08ded8cbdd89368a0",
    "fine_limits28": "c8ec58d78c8dd15853f9c71c161d93b13d5660994246568ee6630ac84ffe5796",
    "fiscal_review": "5d617b8d6a005133e2875a8aa1163cd8bb54693e65f92ae4df998bf288944c89",
    "flows51": "5f0e5c0dc124f49c14bcff0066e139d87ddfa9a1c4f62ccaf986f6ea6dea0118",
    "followup": "0f4916477f5a6f3ab1e7593b2853e2ef94dd6f144ebbf087cdf64b39f6878231",
    "form_timing": "9d9206d3aff8f38ee94537979133f0f1ef8bd90b4c071a6f0f45fc8754f9b791",
    "framework41": "899b0fafde66fd72df307e838f155ad1f3a4b18004474197d5b687d93c4fbe8b",
    "funding_tests36": "5ff53de3d17df0779c81c66048a6dff9519451572947d166148d3f7b7c2080e2",
    "gaps": "10fdd3690c69e1863db229ae77a89b5f774598e2a441ecb32b8cee13b9abfa75",
    "goods_manual": "1614ad1612c75ed0133b5f8e6a6715a0a1642978a4008b52fa8334cf5ad94439",
    "guarantee_cohorts29": "1c00b741279827b0fa4c2aca32ed8b663376f07108536de87fdad1c61289e9cb",
    "hidden_prices": "4530f76808ebd1ca5a4fa0deb6ca754ed975b3fcd0a4271487c4858a39851051",
    "instruments": "37473db32165673765863464995794be7b9ed866d9dfbec49e9856f2cd672ac2",
    "inventory45": "c6d57e85f934fd3449e8b7b706538eb03afe77770cddf770b6c6ab6d580e6ad6",
    "items51": "5e7716de3c6af6eb7262034b81b742cdf1e6cc54bf356838ce439d6f1eacf24d",
    "joint_sets33": "a5bed3aa12dcceeba2ca238413d3b111cd19dc12efd6193b6e99f8a3efee8a65",
    "k_months": "4f6e7ae6a90aafab485c53512f284c7c7e9c41a9660527e8e46f160bce675e00",
    "k_ranges": "3bfcc0d05de463b7f0a4249117cebc6adaa609ad59687fc36bb5249025529b50",
    "k_rules": "8d38c98a06f32e5dd24e11e37b262202f53554dfd43ebc7d1ef8e5bd638d4b48",
    "key_checks": "3af13b0d22be993e0d118e0540f38b8e7ba3e516df3057a683a659e16fd5a8f6",
    "korat_assets34": "0edd3860fe2aea66a210227da35173309fd2c2027a156db5d8608f1c8c70b8a2",
    "korat_contracts33": "3c49a8e4d82bf8b369a59e280ce51c7ed19dab46740de235ab1094b7b521f747",
    "korat_delays34": "3dd7073c471bb265b9f6d675dacf833c5b83b200f15e0ff8b574000506058f7e",
    "korat_groups33": "11272983cdd0feb6fa226b0cedfff51f1f903a2fcc54e698989e2e99363d4a5f",
    "korat_months34": "8b86be8212cf8de7ab735479a969c4beaba4b6141742bd7e4f07e395d80e4c5d",
    "korat_services33": "60f90f8e9fcf0425620422171d25a634be4ea87c033ee74cc146342b0ab9aa10",
    "korat_sources33": "f88bccc76d6cb8788459f2ee11917801b75425b3747e4c412c8bfbd72d9740a0",
    "korat_sources34": "4a99423bbb59a1e94c5432401219baed07ff94c05f326aa70c74a8172840041a",
    "korat_splits34": "4d73efbc2e96e685cfd57aefc7cbecd9582c71587d1c3719d212e264d89870a2",
    "korat_timing34": "6045b02a831c67b8eb71e7ab6ff3bc3535c78fbfcd1c81577c22fa4d4aa55c71",
    "korat_transfer34": "00dfcccaf69717391ae6fe7a01c40a0df336e42914f883829e6507e36894c0c6",
    "later_entries28": "dbd79296d481e18170b7d5e310db2c6caa77665ed92a91594d0ec2ef0defa756",
    "ledger52": "feb5f407a86fcfa0b232c84930491ad3137e09d0e66f3eedbfacfecfd41369f9",
    "legal_forms": "77cfc54df6db9f5fc82ff174a6cb1cfe9ebc118eb5243138da07f8cdd40b3809",
    "levels47": "1a46fde7f3cc49cac6146fcd4f1419b462c6e92fb2511fb5173a3b019f014c57",
    "line_matches": "adf8ebc0cb1cddd26e91fe7245f2e442bb75522d45cdd43ac44dfe71877df185",
    "line_tests": "49d47451103ca23aea1f9ff6b0116a7f28f5360a57839c820cf06af23b4cfae9",
    "link_review": "84636e63f677df377ef8c861659a91f4fd0804abd8567f76bf6a5e80b5dad76f",
    "linkage42": "d0d919bbfaa43a82e2fb44274b63370d7a735c6dbdf0c48fde57837091d2734f",
    "lookup47": "bd73f9b1bbefc7e0ad338e707a49e5de977db20193327d36c0e9767c43929dfc",
    "mask_cases": "693a1fd54d75e514cb4713e57f34b36486d48a399831862bd34c8f33727f9aa8",
    "mask_tests": "9b85fb12fd0debbd8695f13417abd326cbbdf5304fd257f647248d2b079b69af",
    "matched_orders30": "20e83a0a7427d4bf2580fe8d9a7d5dc8cf049282f64584cbe16cf2cefcbd141b",
    "method_counts32": "2e2d6410dfe9009161c24af156694e622560592f186744478de542137c585fc7",
    "monthly53": "48423069eadbef08024dd6c77483670f300bf592d3ba0a0790832cdd3871ae29",
    "monthly_crosswalk": "cece7d857364e631a1f5e77ff0354c6da240fb4d1bb1b8c73d4a5abf928a1aac",
    "monthly_pool": "1caf90ab066f09bbe92605903c74f6aa0e5b35be3a84c878dd554ae55d11209d",
    "monthly_reading": "db18f037881006a286ba20a5641773d27d360e1a2ac85aa920e12df837b1b6df",
    "monthly_sources31": "eec71ba5b41e3cd81a485045fbd96081df92fed14e88eb7912486e9082155e04",
    "movements53": "62196520f6933badb3a21b933379d630652328d75fac2a4e85f54e8f5ac51d74",
    "nearby": "9b7b52786b9979300f918d542255088755c9601a76fa1a82e318672d51e8861e",
    "observed48": "1663715434148c163f026c85e7fe319f1628a08b77b2bd694fb8f49388639ceb",
    "offer_check38": "38646604adb63eb9d8e55718910da73a5b5db1d6e54faf8ed3b1f4c044b9d0f3",
    "offer_checks30": "d46316870d73e8d2503641784cb38f756eac2a3064a9e09ce7001973d5f734f6",
    "offer_rows28": "ed1a42638f7c15a1bccd7c324bae653a9d6f6dfd00481a82d0a7bf7d5ede9bee",
    "offer_rows30": "078d71136b4748c3ba3a298460cf5f1c77b535bb0f2c7e4e16ae16803eb45055",
    "offer_rows32": "c13a424b6b297498e8b7eb473b932d3f2e5645721ef0270168138ed556b9f964",
    "office_choices": "a42f620c1afb75cdf7a9d76ca9164e8d72947f10539209d481801274131b022e",
    "office_periods": "370b88dd9c0f03f4f88885202ec06178aff6805e2926f1b63c12a2e680b47f93",
    "office_refresh": "c6278b7c963c81759c487f63e84f5d88cc793d24915e7838f37c19919456c538",
    "office_sources53": "67816a51234f8300e162de8ae5d9359d15a7411cb45927a720feaead27d0e6c4",
    "office_stocks": "1b5b9c1bdedf4ed1e2c30df0d26a633be78c7f1048a459925a0de8516949be3c",
    "office_trace": "f4c565faac1bce26382d3608cacec08e170d7c5ade19f31dec78f2f798cbe66e",
    "offset_limits": "1fa23ac586160928a36c60d8305e3d32ac0c539172dd86c0ae877b96c72b69d3",
    "omission46": "47213f4cf1a17c12bb17356cf47a10132a1ccb8235b5eaa1971efa860c4217fe",
    "opening_floor": "541f143b5325e9c6fc827bec2292790348be1fbd17cc72d5d1ed40c615adc5db",
    "opening_matches": "8811def418f44ccbc30425ac6e2ab5f92b2635b7757bc99c3668d12e29f9365c",
    "opening_pairs": "2a5e96579fe0ce4f887722324a4d25b01176fd551b12def45d32ee46cc1a2905",
    "opening_tests": "b41fb0bf810ee766fce86af5e53f62f0f26df166d7b9505b58015a71e0a2edda",
    "order_chain29": "ca0248962ad2c7e70b4b660905bde4dd4bc039ada3e1088a458f922d9fe230de",
    "order_links32": "9065205d628d74b0c14e67160a7922dcaf4fb9caa3a60079a04f4e9b183a2bcd",
    "order_review28": "cc014e3bdd9d630b7116d49f91abf5fc9da3bf79fdb17adf649ab77074018185",
    "order_sources": "3a6c1c8ac4271c07d4bd90d80b3fd8265899042c3217d0229eacca1dcab2cd05",
    "outage_index": "4a9dc13d642a3008586e13eb517f3b6c205f9559b968a0163843b6292f4cac96",
    "overlap_checks": "4479ea068fc98372c56bbc4bf075a93f296474cfd2f8213da44a96f8e84ed681",
    "overlap_inputs": "be2bf2dbe386791a5d7b202d98b8efacd1548381b70beaeb6bde6d55b8f009cc",
    "overlap_stress": "ee0d69224d1b0179505f6da424ff86a23b586043ae77735503850e52e2aba2b9",
    "package_clocks": "0f5bb12404b19ebf2e41b8dfcfbb3733f9d8680ca026fbf796cc8b2ae7c37cc6",
    "pair_candidates": "e35226676cc0fe07e992092a8c8c4491c7a8a973491e4e2f13c64135a3e989eb",
    "paired_balances": "7d91cc117c940b4c895dc85136e2ee3248e6a5e49fd29fb23b46d9fcf5028fae",
    "paired_paths": "1c8d8516a3055b4fb3fccd59bea2e10aedd8574233c673530b492eebdebbcc1c",
    "pathways47": "568e76a28b451af6aa41e3ddcd742eb468a4935c8df38c85257bbbfa92517825",
    "plan_bridge35": "829191758218974e4f5e3c02f195291f051f649e9dffb4ac59795f25783adebf",
    "plan_lines35": "c7ea288c4f4cb253e3826d7acbbc9b30093ad5525d9de0f6a27f0f2d550658dd",
    "plan_sources35": "ae512f18a3f9c91ef704314316c294ffc85d2da48fd977f1f6908a2e1f1acc3d",
    "plan_totals35": "b31c9f8b3a49d54bde3ae4bf863a1d0dea57c6cd07fc301446be79ba68c77010",
    "portal_files32": "f5e869d4604952388ff31daa96032315eebe74690821d42e70eca8b06dc7853b",
    "portal_lines32": "2485335a908da347cea54315059613c92b36e878dbe715f7c8e9d8ae5649486f",
    "position_checks": "57cf778a7295f74c45e81ffba795e6ae655555a5b5e166cf935a36c292dca564",
    "posting_limits": "e58cb5fafd480fe2d195182a70b6f074af03213013104c914ad53e120c711998",
    "posting_offsets": "ae88058d046fae96e1ad938b2955c2fea69f31d0301d5834836f20180da43f74",
    "posting_tests30": "78f58821941cd4e97a58420a58e20b13c7d10d4fcbc1aaf96353cb97dae8f631",
    "posting_windows": "94259f1a2c422b96aba443fdb3ff68dca1a462b87b3fb1a378b1c084970549cd",
    "precision40": "9568464d7577654a462b3651d7735d41150c007aa59588248e4329d08e8cead9",
    "price_checks37": "444db7d77b639f563a0f91cda60454117cb1c67615c031c10fce0b69fafea35b",
    "price_fields35": "2a8ad1a371ab268c50ca45ce3322edd3716679179bb09daaea180fca6e2580cc",
    "price_intervals": "2798313cf07439f0bab13ad6b94aaae4a34db48e7da03a79132f2b70450f52d6",
    "price_models": "bdb4ce2b8081a02ea927c0aa6017359eea004b0eca2f0f68cae9bb7f45886065",
    "price_steps28": "7d563ac13a6e8c76dc3a82f873cb3de0a9e59de027390c1630dfd1429b12a8e2",
    "prior_orders29": "6eecb7936b92480a10c441f8ba30ddd29370b92e9e905321b2c422ca43bffcfb",
    "progress": "93c2555ab49f33134b2bd42e575a8839c703a01657d6e498e527b711fa0bbeae",
    "project_checks": "a48ab1f6ebddd328486d95d266a170f7b37eea825387bb346557faf768ef9b59",
    "quantity_tests": "47eae1f0cd231ded20546c79aa527f46f4c2768dfa3cb03ba4153041c83b5327",
    "recovery": "337a2a87e44049df9487030772e36a7098755fd83132efabcb3399a728c85555",
    "reference_counts44": "fc03881aee79cefb739ed56242201054ef285712067a2a6149f322e146b534f4",
    "reference_files44": "fb214db5c7060deebcf7a25f52fbf2975a8d8d1d5eeff5c68f50924459a582a0",
    "reference_rows44": "d9531555e850d57dce597f3b8f000de624a3a41c152915a5817bfd3849021b6f",
    "reference_tests28": "2aa499301668abc4c84f678bc4b8d4604246ab2c16a4f70144948a40237b5d6e",
    "reference_totals29": "55eb00164955c8bdedef791f640b1e1f7e3b76d3dd2d97a5dac992a8a11a50ac",
    "registers": "e6ecd2d7dc18ea57a37cfa1bc7fc04f0aa29eb13b04fdebd2f98e12adaf9098c",
    "release_limits28": "0a24d356182a1a9aebfcc626bc55a26427eb81e433191975479a13282c5ca3e7",
    "repeats31": "15a86a745d585feb1557c167e3de7a37e641679ce06761fad38586f566dd805d",
    "report_check": "a26e5d6a7ec7ddfed267b9abfc913515ca14f6d88d34d769a9f66bb19706bc4b",
    "reports51": "8968b95539260f46658e5b497c25bb6b44f42582a35577bd159a17da2f41fd59",
    "residual46": "08ffa283ed9311a2c0eaad140bee28d5c5f6fdfff2a664adddd746177ed838f9",
    "revised_checks38": "0019bc850e5dcbeb75f9fc3e2a0432dc1c7ba55ec92474b7787f11370c8c39f7",
    "row_checks": "6ce97f581052c0a4cb44fa3fd0acb38e3e00fbfafce7d1bbbbff9b9210c1528b",
    "row_order": "d61ebb733834e9bdf17c9f057d2f37634a941bc9c59411f2f0809d7f91057527",
    "schedule_index": "7a2da153cf082bff98e846a8e8fd2135536d2e75047ba1f7986076d77d21a416",
    "scope52": "61a1e07a8df56cbcc9f51fa3041e059962651d9a1929b93d47f749b9d3dd42e4",
    "search_refresh": "adb639ffad065842aef8f3a8305996b471de5857ce1a8ee7390a9c9d3dd2e5c8",
    "security_bridge29": "271bcb1a63af805a160ce5995c8b82d62f88276dc7114c89038762c4b3e9a5a9",
    "security_sources29": "823b37f11141f67d73680b06c41f3395173392a0deb01461157359713121d35f",
    "selection_checks": "44adbb01e7965e6f39d0de8a33d44708a43a4a8178a205c4f78ea1765ce95b30",
    "selection_controls": "00a82b191f6f9c16aa046b35a8a54df0c308981e04fd63b29ae648f9214f073d",
    "selection_log": "6a25254971b260ec509674c00c5f05726d8c9cad09f029e708af8086c566de81",
    "selection_months": "f655ca82348e2e7a94bba1d26c545a310daba0661d19461e109bb950d461e6df",
    "selection_rows": "0394b4b19b0fec088a7cc11815b856b5a35b13314dc2ed0a6164141d77818637",
    "service_basis": "bb628b396fc00d38130ccdcc3aadf94461586fb19dcca29f87f49ac059317d4f",
    "service_contracts": "524702f7e75e6bd94b37c19a590aa9e5b323bd6e612cfbfa911deea7365721d5",
    "service_returns": "544f5c8d3ceae6895a49ab9189f7fdb2129fe6a2f5330e29bd0041c2f3ed6ded",
    "service_sample": "6ce9dd5996139e4751beaba8fe85b64fbfe37e8a51ddc9b2b311203dc629c405",
    "service_sets33": "ecfce2a722ab1c8369d624bca1236684310b2dfcd7dcb730f0c66a420f652aca",
    "service_terms28": "9d4befce8934b4e3cacf911a7d9fb4bc3c6816c5f8238740c163a5d1e425c57c",
    "sheets31": "f426924afc379ab0c8ee375e77a4faae2cc352a52333e5a64a5f5301bd845e2c",
    "source_checks": "d6a6d779a154b7138fc93a18c78d837d417451827720cbf24befccd4ada0990e",
    "source_clocks": "d84fdea7f71360e959bb559df7182d0c372c2f8a5e3881a1e726a770e63c31e7",
    "source_files": "917efe990db2908a5e6be1ab8c9d67ba82f84467df5394f2660c541ce7b85652",
    "source_lines30": "062964fc580ebb52518acc23e42f50d796ab31f038fb37f08ae15fb8fe745b98",
    "source_parts": "5ea07af3a0159c7b8f295edcafb7bd421c92026a38ef4b1afecbcc22e7a2ff6a",
    "sources51": "b36965ad21270b5dc2e6af2c4d3dbd1721b374f5c653ecf8caad8d6c8de94e50",
    "sources52": "e80342aac067d70b1488c05d7b848adc18d890416cb9f32a6789016bf43f8310",
    "split50": "3a8d592cfeca708bb795bfbc27eb66b1824a0f01896ca285c3e1c554df167672",
    "stage_blocks": "a8b335517d540ac2c2e61c57a15603773e21d273e7c3d70e75ac113e00afd273",
    "stage_check": "c17618f81dfbdb299a8c844d230b9c43d8e0c9e72904cb4a29d566ba3446cbe1",
    "stage_inputs": "0e2407d521ed84c160769ec3ae2847d375b42661b00bf23e76f46129aa46aafc",
    "stage_order": "6720436f3c572ea6d2dfcfcacb9f76c11d874f0080a63e98eff24925ee85caa6",
    "status_groups49": "30c7a6f068129fbb23ffc55af914d764e2c01ac5fde569ea8cf8dd96cffe5353",
    "status_pairs49": "1985a2328a1c7da1dd4088902a808982163622b7eca552b6ad96ee9ff1874e23",
    "status_sources49": "6ae41275e3321c28c37530ea0169fdc418a8523769e28af142075c997f3cdcb3",
    "stock_paths": "f1de994c3f25051c01d2519c86d310ca12c7046a70b535396173014fb114c0f0",
    "strata50": "6983c3d886eee5c6fdfd46ab52b960108d1c1cca8e58759e63fccf8ab98643fb",
    "survey_checks39": "bfbc43cb8de7da7e5adac5a6acde14c279d2d5f3fa06c93e0cb617bd4d0f340b",
    "survey_lines": "8469f4022dfa44d83f0a8109e33a57e23a7170b7dc397746fc380c2b03e9b523",
    "survey_pages39": "8b87132c86966c72012db2d4fa9236d4d143ddec2c8d88b35c90eb6f58fc758d",
    "survey_prices39": "a6104fc9cffbd058777750b951880ffee9dcaa801864a7a221e799f7fc1ebc01",
    "survey_reports39": "79dc4f810c540b515ace5885b830161ac0adcdbba692e9e1855e5574bef0ec2b",
    "survey_sources39": "0fab20dc50a1e7dd1d4efd6c73a592c355273ecd2e5f1b7ba907ca2afa59c8fe",
    "switch47": "878610eb569cea3e6312650f1da909e218dfe4bd97af952c51ca02e70b583686",
    "tender_objects29": "c50f6ccb53dd8a2c0c3f4cfade2fd6860e88aab27935624881c133989ef8fe4a",
    "timing40": "7446267366858b7708dbd79de9339535ee5fabe1e58b004ece1730101a393389",
    "timing49": "b6d9a5f4bfeeb9cc47cdb793232201b3db27cf5fc1d1349dac00ad3e47c87562",
    "timing_checks": "49a9dd1407094d3f1a03b024e3567166df5200ff6cfe832c89bdb1a86e51f36c",
    "transfer_checks36": "1353b0ce6e124eb72744d0960b5125507124aaaf7e405e42bad0562c7b792d4f",
    "transfer_items36": "1f241b84d4f817c650060d2ae76c6b69f2d2cadbfd4a48f14c305662e66a687c",
    "transition_sources": "29a7e4f56e8648db1bbc63b51a073e07ee4c52344fcc7978118a21f21598bf98",
    "transitions53": "274c1f0e5beed2db39b55fc28015f2bd44aa9a8f956c9f9d6d7fa555bf6c5f4d",
    "verified": "523d4f6cf9e1a502b980a28834cae27f82fb650aa4bb131c9cd468584e05ae18",
    "whole_fits": "b69f1a237842e768875ac06b82749eefe403f730252e463a76a1862fa699aa39",
    "window_controls": "6ebd1b6d30f4d12273b665988e700299c1168d520a2f623057506cef5f6c188f",
    "year_window": "2ecba7ce93c793a62773798b0fbd54f5d4e7d104b0b6611febbed2fbd1061248",
    "years45": "5531ea91bc8a8b0f25a6d51aeb87615df95af345e2ca9ec7811c4c9712e6454b"
}
for name,required in content_hashes.items():
    verify(sha((here/(name+'.csv')).read_bytes().replace(b'\r\n',b'\n'))==required,name+' content differs')
def table(n):
    where=here/(n+'.csv')
    verify(sha(where.read_bytes().replace(b'\r\n',b'\n'))==content_hashes[n],n+' content differs')
    with where.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f);data=list(reader)
        verify(len(set(reader.fieldnames))==len(reader.fieldnames),n+' duplicate columns')
    for r in data:
        verify(None not in r and None not in r.values() and ((r.get('unit') in ('Khorat','Udon') and re.fullmatch(r'20\d\d-\d\d',r['period'])) if n in ('office_periods','account_checks','offset_limits','office_trace') else (r['case_ref'] in ('Sa_Kaeo','Toner','C1','C2','C3','C4','C5')) if n=='row_checks' else bool(re.fullmatch(r'20\d\d-\d\d',r['month'])) if n=='k_months' else bool(r['section'] and r['variable_weights']) if n=='k_rules' else re.fullmatch(r'\d{11}',r['id'])),n+' shape')
        verify(not any(re.match(r'^\s*[=+@-]',x)for x in r.values()),n+' spreadsheet syntax')
    return data
def keyed(n):
    raw=table(n);d={r['id']:r for r in raw}
    verify(len(raw)==len(d),n+' duplicate ID')
    return d
b=keyed('benchmark');l=keyed('verified');q=keyed('recovery');g=keyed('gaps');c=keyed('conflicts');r=keyed('registers')
a=table('context');e=table('bids')
verify((len(b),len(l),len(q),len(c),len(a))==(695,157,372,6,8),'cohort')
verify(q.keys()=={i for i,u in b.items() if u['source']!='ACT'},'recovery frame')
verify(g.keys()=={i for i,u in b.items() if u['listed']==''},'unresolved identity')
verify(r.keys()=={i for i,u in b.items() if u['source']=='EGP'},'official sources')
verify(len(g)+len(r)==274 and not g.keys()&r.keys(),'partition')
verify(c.keys()<=r.keys() and not c.keys()&g.keys(),'historical six')
verify({u['id']for u in a if u['role']=='market_inquiry'}==c.keys() and all(not u['listed'] and not u['pair'] for u in a),'price inquiries')
by=defaultdict(list)
for u in e:
    k=u['id']
    verify(k in q and u['source']==b[k]['source'] and u['alias'] in ('PGE','B','other'),k+' offer source')
    by[k].append(u)
for k,v in b.items():
    verify(int(v['satang'])>0 and v['method'] in ('EB','SEL') and v['winner']in ('PGE','B','other'),k+' contract')
    p,peer,both=[v[t]for t in ('pge','peer','pair')]
    if k in g:
        verify(not any([p,peer,both,v['source']]) and not by.get(k) and q[k]['decision']=='UNKNOWN',k+' unknown')
        verify(g[k]['stage']=='UNKNOWN' and g[k]['method']==v['method'] and g[k]['fy']==v['fy'] and int(g[k]['archive_count'])==int(g[k]['archive_readable'])+int(g[k]['archive_missing']),k+' archive')
        continue
    verify(v['stage']=='listed' and int(v['listed'])>0 and p in ('True','False') and peer in ('True','False') and str(p==peer=='True')==both,k+' membership')
    if k in q:
        z=by[k];labels=[x['alias']for x in z]
        verify(q[k]['decision']==v['source'] and all(q[k][f]==v[f]for f in ('listed','fy','method','pge','peer')),k+' mirrors')
        verify(sorted(int(x['slot'])for x in z)==list(range(1,int(v['listed'])+1)),k+' numbered slots')
        verify([str(s in labels)for s in ('PGE','B')]==[p,peer],k+' aliases')
    if k in r:
        u=r[k]
        verify(u['listed']==v['listed'] and u['dga_satang']==v['satang'] and u['method']==v['method'] and u['fy']==v['fy'],k+' official comparison')
        verify((not u['passed'] or 0<=int(u['passed'])<=int(u['listed'])) and 2550<int(u['egp_fy'])<2580,k+' evaluations')
        datetime.date.fromisoformat(u['submission_date'])
        verify(u['source_url']=='https://process5.gprocurement.go.th/egp-agpc01-web/announcement' and re.fullmatch('[a-f0-9]{64}',u['sha256']),k+' provenance')
        verify(int(u['award_satang'])>0 and (u['basis']=='equal')==(u['dga_satang']==u['award_satang']),k+' unit check')
for k,z in l.items():
    if z['buyer']=='กรมสรรพสามิต' and z['method'] in ('EB','SEL'):
        verify(k in b and all(b[k][j]==z[j]for j in ('listed','source','pge','peer','winner','method')),k+' legacy view')
verify(sum(int(z['satang'])for z in l.values()if z['winner']=='PGE')==234042160000,'legacy award sum')
verify(371600177+3140688823==int(r['67109033360']['award_satang']) and r['67109033360']['basis']=='member','venture scope')
verify({k:int(r[k]['listed'])for k in c}=={'67089364949':2,'67099422829':3,'67099551533':2,'67099551787':3,'68099400450':2,'68099469706':3},'six receipt counts')
verify(r["62087576777"]["listed"]=="8" and q["62087576777"]["price_check"]=="cross_document","eight-filing evidence")
verify(r["62087576777"]["sha256"]=="67c806768632818711cddd1a56702905f903643ad8092a0d48d9313bd374299e","opening summary digest")
verify({u["winner"]for u in b.values()if not u["listed"]}<={"other"},"all focal awards covered")
verify(sum(v["winner"]!="other" for v in b.values())==97,"award cohort")
composite={k for k in r if q[k]['price_check']=='cross_document'}
verify(composite=={'66037298094','62087576777'} and all(b[k]['pge']==b[k]['peer']=='False' for k in composite),'two separate cross-document controls')
verify(r['66037298094']['listed']==r['66037298094']['passed']=='2' and r['66037298094']['award_satang']=='1572880000','second count')
verify(not g and len(r)==274 and sum(x['pair']=='True' for x in b.values())==45,'complete project-level scope')
verify(len(r)-57+len(g)==217,"v15.5 partition")
for src in ['ACT' ,'DGA','XLSX','EGP','']:
    rows=[v for v in b.values() if v['source']==src]
    print(src or 'Unresolved',len(rows),'projects,',sum(t['pair']=='True'for t in rows),'observed overlaps')
print('Cumulative e-GP filing rows',sum(int(x['listed'])for x in r.values()),'assessed',sum(int(x['listed'])for x in r.values() if x['passed']),'passed',sum(int(x['passed'])for x in r.values() if x['passed']))
print('PASS',len(b)-len(g),'usable lists among',len(b),'projects and',len(g),'unknowns')

annual=keyed('annual')
verify(len(annual)==17 and sum(int(x['printed_names']) for x in annual.values())==59,'annual report rows')
for k,t in annual.items():
    verify(b[k]['method']=='EB' and t['report'].startswith('https://www.excise.go.th/'),k+' annual reference')
    z='buyer_only' if k in g else ('count_and_labels_agree' if all((b[k]['listed']==t['printed_names'],b[k]['pge']==t['printed_PGE'],b[k]['peer']==t['printed_B'])) else 'different')
    verify(t['comparison']==z,k+' separate comparison')
print('PASS   annual list comparison kept separate')

A=keyed('agreements')
verify(len(A)==20 and sum(int(v['root_rows']) for v in A.values())==29,'contract display scope')
verify(set(A)=={k for k,v in r.items() if v['basis']=='other'}-{'63017545442'},'previously identified cohort')
groups=Counter()
residual={}
for k,x in A.items():
    z=r[k]
    verify(all(z[n]==x[n] for n in ('method','fy','egp_fy','award_satang','dga_satang')),k+' frozen roles')
    verify(datetime.date.fromisoformat(x['notice_date'])<=datetime.date.fromisoformat(x['contract_date']),k+' order')
    verify(x['scope'] in ('member','conflict','contract') and re.fullmatch('[0-9a-f]{64}',x['capture']),k+' code')
    d,contract,award,notice=map(int,(x['dga_satang'],x['contract_satang'],x['award_satang'],x['notice_satang']))
    verify(all(a>0 for a in (d,contract,award,notice)) and d!=award,k+' estimates')
    if x['scope']=='member':
        verify(contract==award==notice and contract==int(x['other_member_satang'])+d and x['root_rows']=='3',k+' member partition')
    else:
        verify(not x['other_member_satang'],k+' not a member decomposition')
        if x['scope']=='contract':
            verify(d==contract,k+' contract linked')
        else:
            verify(contract!=d and contract!=award,k+' differing contract')
            residual[k]=d-contract
    groups[x['scope']]+=1
verify(groups=={'member':4,'contract':14,'conflict':2},'stage counts')
verify(residual=={'61077369414':8592683,'63107292670':57461372},'outstanding signed differences in satang')
verify(sum(int(x['other_member_satang'] or 0) for x in A.values())==13356190000,'member totals')
verify([k for k,x in A.items() if x['notice_satang']!=x['award_satang']]==['65107013923'],'notice exception')
print('PASS   20 project controls and 29 contract rows. Two contract differences remain open.')
print('These checks test transcribed amounts. They cannot establish the reasons for changes or any actual disbursement.')
F=keyed('field_audit')
T=keyed('followup')
verify(len(F)==328 and len(T)==4,'case audit counts')
verify(set(F)=={k for k,v in b.items() if {'2561','2562','2564','2566'}&set(v['fy'].split('|'))},'fixed fiscal slice')
verify(Counter(x['contract_fields'] for x in F.values())=={'month':92,'multi':4,'zero':1,'exact':231},'reference categories')
verify(sum(int(z['archive_rows']) for z in F.values())==336,'contract row counts')
for k,y in F.items():
    verify(y['same_date_amount_bag']==y['same_status_bag']=='1' and 0<int(y['archive_rows'])==int(y['detail_rows']),k+' dates, status, amounts')
    verify(int(y['contract_total_satang'])==int(y['archive_project_satang']),k+' line total')
    verify((y['same_project_total']=='1')==(int(y['detail_project_satang'])==int(y['archive_project_satang'])),k+' basis')
    verify((y['contract_fields']=='multi')==(int(y['archive_rows'])>1),k+' multiplicity')
verify([k for k,y in F.items() if y['same_project_total']=='0']==['63027145391'],'cross-year case')
z=F['63027145391']
verify(2417500000+493300000+int(z['contract_total_satang'])==int(z['detail_project_satang'])==2949980000,'fiscal scope bridge')
for k,v in T.items():
    verify(v['resolution']=='open' and v['archive_satang']==v['dga_satang']==F[k]['contract_total_satang'],k+' archive')
    verify(v['reference_pattern']==F[k]['contract_fields'] and int(v['archive_sequence'])==int(F[k]['first_sequence']),k+' reference pattern')
    verify(re.fullmatch('[a-f0-9]{64}',v['archive_file_hash']),k+' archive digest')
    if v['issue']=='amount':
        verify(v['egp_satang']==A[k]['contract_satang'] and int(v['balance_satang'])==residual[k],k+' exact residual')
    else:
        verify(k in composite and v['issue']=='receipt' and v['blank_assigned']=='no' and int(v['matched_nonempty'])+1==int(r[k]['listed']),k+' receipt')
verify({k for k in T if T[k]['issue']=='amount'}==set(residual),'same outstanding projects')
z=T['63107292670']
verify(int(z['earlier_budget_satang'])+int(z['annual_budget_satang'])==1703340000,'two-year budget')
verify(int(z['annual_budget_satang'])-int(z['reduction_satang'])==int(z['egp_satang']),'conditional budget match')
verify(int(z['dga_satang'])-int(z['annual_budget_satang'])==53879965,'remaining difference above the allocation')
print('PASS   328 projects, 336 contract lines, 93 literal differences among 324 single contracts')
print('PASS   two cross-source balances and two unidentified receipts remain open')
R9=keyed('report_check')
S9=keyed('drafts')
P9=table('office_periods')
L9={(z['unit'],z['period']):z for z in P9}
verify(len(R9)==6 and len(S9)==3 and len(P9)==len(L9)==53,'new controls')
verify({k for k,z in R9.items() if z['award_key_in_offers']=='no'}=={'62087576777','66037298094'},'key coverage')
for k,z in R9.items():
    verify(z['known_filings']==r[k]['listed'] and z['dga_satang']==r[k]['dga_satang'] and z['award_satang']==r[k]['award_satang'],k+' comparison')
    verify(int(z['known_filings'])-int(z['offer_rows'])==int(z['award_key_in_offers']=='no'),k+' row counts')
    verify(re.fullmatch('[a-f0-9]{64}',z['report_sha256']),k+' print digest')
    if k in T:verify(z['contract_satang']==T[k]['egp_satang'],k+' prior observation')
for k,z in S9.items():
    verify(sum(map(int,z['weights'].replace('%','').split()))==100 and k in R9,k+' schedule')
    verify(re.fullmatch('[a-f0-9]{64}',z['source_sha256']),k+' package digest')
previous={}
for (unit,month),z in sorted(L9.items()):
    sequence=int(month[:4])*12+int(month[5:])
    fields=[z[t+'_satang']for t in ('opening','debit','credit_magnitude','closing')]
    tag='no_pair'
    if z['status']=='present':
        o,de,cr,cl=map(int,fields)
        verify(o+de-cr==cl and min(o,de,cr,cl)>=0,month+' row equality')
        if unit in previous and previous[unit][0]==sequence-1:tag='same' if previous[unit][1]==o else 'break'
        previous[unit]=(sequence,cl)
    else:verify(z['status']=='not_identified' and not any(fields),'missing cells')
    verify(tag==z['continuity'],month+' opening continuity')
verify(Counter(z['continuity']for z in P9)=={'same':41,'break':6,'no_pair':6},'month comparisons')
def n9(u,t,f):return int(L9[u,t][f+'_satang'])
def v9(k,f):return int(R9[k][f+'_satang'])
by,ph,bp,pk='61077369414','61067298418','63107292670','63057174068'
verify(n9('Khorat','2020-05','credit_magnitude')==v9(ph,'contract')+v9(by,'contract')==1612788417,'pooled credit')
verify(v9(by,'dga')-v9(by,'contract')==v9(by,'award')*30//100-n9('Khorat','2019-10','debit')==8592683,'first residual')
verify(n9('Udon','2022-09','closing')==v9(bp,'contract')==1359088593,'September balance')
verify(v9(bp,'dga')-v9(bp,'contract')==v9(bp,'award')*26//100-n9('Udon','2022-06','debit')==57461372,'second residual')
verify(v9(pk,'award')-29059004+16003849==v9(pk,'contract'),'Phuket nonmatch')
def subsets9(k):
    weights=list(map(int,S9[k]['weights'].replace('%','').split()))
    distribution=Counter({0:1})
    for x in weights[:-1]:distribution+=Counter({a+x:i for a,i in distribution.items()})
    distribution[100]=1
    return distribution
verify(subsets9(by)[30]==7 and subsets9(bp)[26]==21,'nonunique subset percentages')
print('PASS 6 report controls, 3 drafts, 53 monthly observations, two numerical reconciliations')
print('No assignment of a blank receipt, transaction link, payment, or reason for a change follows from these tests.')

# Office trial balances. Select only changes on codes reported on both sides.
from itertools import combinations
import sys
Q10=table('account_checks'); U10=table('row_checks')
verify(len(Q10)==258 and len(U10)==7,'comparison scope')
def signed10(z):
    return int(z['magnitude_satang'])*{'up':1,'down':-1,'flat':0}[z['direction']]
ops10=defaultdict(dict)
flow10=defaultdict(dict)
for j,z in enumerate(Q10,2):
    k,m,g,t=z['unit'],z['period'],z['ledger_item'],z['measure']
    a10=signed10(z)
    verify((k,m) in L9 and abs(a10)==int(z['magnitude_satang']),'month source and sign')
    if t=='boundary':
        verify(a10 and g not in ops10[k,m],'unique changed account')
        ops10[k,m][g]=(a10,z['offset_member']=='yes',j)
    else:flow10[k,m,g][t]=a10
for key,h in flow10.items():
    verify(h['opening']+h['debit']+h['credit']==h['closing'] and h['debit']>=0>=h['credit'],'posting totals')
w10='construction'
A10='structures_clearing'
def flowval(m,g,t):return flow10['Khorat' if m<'2021' else 'Udon',m,g][t]
FY10=sum(z['debit'] for (k,m,g),z in flow10.items() if g==A10 and m<'2019-10')
gross10=flowval('2019-10',A10,'debit')
oct10=n9('Khorat','2019-10','debit')
verify(FY10==684053000 and gross10==599567317==-flowval('2019-10',A10,'credit'),'structures clearing')
verify(FY10+gross10-oct10==v9(by,'dga') and FY10+oct10==v9(by,'contract'),'Bua Yai, gross only')
def sept10(g,t):return flowval('2022-09',g,t)
def gapval(m,g):return ops10['Udon',m][g][0]
stage10=-gapval('2022-08','goods_receipt')+sept10('work_clearing','debit')
may10=n9('Udon','2022-05','closing')
verify(may10+n9('Udon','2022-06','debit')+stage10==v9(bp,'contract'),'Udon, selected movements')
verify(may10+stage10+v9(bp,'award')*26//100==v9(bp,'dga'),'Udon, post hoc reconstruction')
verify(sept10('other_equipment','opening')+sept10('work_clearing','debit')==n9('Udon','2022-09','debit'),'equipment check')
verify(v9(bp,'award')-int(T[bp]['annual_budget_satang'])+gapval('2022-07','goods_receipt')==50000,'near miss')
verify(sept10('other_guarantees','debit')==-sept10('other_assets','credit')==(v9(bp,'contract')*int(S9[bp]['retention_pct'])+50)//100,'rounded draft-rate check')
# Optional exact enumeration by complementary sums. No float arithmetic.
# Pair a map of signed partial sums with two streamed lists. Each bit is
# one original ledger row. Equal amounts on different lines stay distinct.
limits11={z['period']:z for z in table('offset_limits')}
def full10(target,core,other):
    def lists(vals,base):
        a=[(0,0)]
        for j,v in enumerate(vals,base):
            bit=1<<j
            a.extend([(t+v,mask|bit) for t,mask in a])
        return a
    other=sorted(other,key=abs)
    split=min(20,(len(other)+1)//2)
    first=other[:split]
    d={0:[0]}
    for j,x in enumerate(first):
        step=1<<j
        # Snapshot the list references before appending. Always replace,
        # never mutate a list read during the same iteration.
        for t,prev in list(d.items()):
            d[t+x]=d.get(t+x,[])+[mask|step for mask in prev]
    middle=(len(other)-split)//2+split
    f=lists(other[split:middle],split)
    g=lists(other[middle:],middle)
    complete=(1<<len(core))-1
    matches=[];alt=[]
    for z,r in lists(core,0):
        for a,p in f:
            want=target-z-a
            for b,q in g:
                possible=d.get(want-b)
                if possible is None:continue
                for m in possible:
                    hit=((m|p|q)<<len(core))|r
                    matches.append(hit)
                    if r!=complete:alt.append(hit.bit_count())
    verify(len(set(matches))==len(matches),'duplicate subsets')
    # An exact proper subset exists iff some already accepted minimal set
    # is contained in the current one. The difference sums to zero.
    minimal=[];cost=[]
    for mask in sorted(matches,key=int.bit_count):
        if any((mask&x)==x for x in minimal):continue
        minimal.append(mask)
        terms=[v for i,v in enumerate(core+other) if mask>>i&1]
        verify(sum(terms)==target,'minimal sum')
        cost.append(sum(abs(x) for x in terms if (x<0)!=(target<0)))
    ref=limits11[month11]
    obs=[len(matches),len(matches)-len(minimal),len(minimal),cost.count(0),minimal[0].bit_count(),minimal[1].bit_count() if len(minimal)>1 else '',min(cost[1:]) if len(cost)>1 else '']
    verify([str(v)for v in obs]==[ref[k]for k in ('exact','reducible','minimal','single_direction','shortest','next_size','least_reverse_satang')],month11+' irreducible subsets')
    print(month11,'inclusion-minimal',len(minimal),'one direction',cost.count(0))
    return len(matches),len(alt),min(alt) if alt else None

truth10={'2019-02':(8650,0,None),'2021-12':(8,0,None),'2022-02':(8192,0,None),'2022-07':(2136,1556,10),'2022-08':(8497,4296,10),'2022-09':(1024,0,None)}
examples10={'2022-07':[133,140,141,142,146,154,158,163,164,170],'2022-08':[174,182,183,191,202,204,205,207,209,220]}
tests10=hits10=pairtests10=pairhits10=0
verify({m for k,m in ops10}==set(truth10),'six breaks')
for (k,m),group in sorted(ops10.items()):
    w,yes,j=group[w10]
    before=(datetime.date.fromisoformat(m+'-01')-datetime.timedelta(days=1)).isoformat()[:7]
    verify(yes and n9(k,m,'opening')-n9(k,before,'closing')==w,'boundary matched')
    other=[(a,ch,j)for g,(a,ch,j)in group.items()if g!=w10]
    core={j for a,ch,j in other if ch}
    verify(sum(a for a,ch,j in other if ch)==-w,'shortest match')
    if m in examples10:
        rows=set(examples10[m])
        verify(not core<=rows and len(rows)==10 and sum(a for a,ch,j in other if j in rows)==-w and rows<={j for a,ch,j in other},'different offset')
    for size in range(1,6):
        for items in combinations(other,size):
            tests10+=1;pairtests10+=int(size<=2)
            if sum(x[0] for x in items)!=-w:continue
            hits10+=1;pairhits10+=int(size<=2)
            verify(core<={x[2]for x in items},'short match drops a member')
    if '--all-subsets' in sys.argv:
        month11=m
        actual=full10(-w,[a for a,ch,j in other if ch],[a for a,ch,j in other if not ch])
        verify(actual==truth10[m],m+' alternative count')
        print(m,'all sets, alternatives, minimum alternative size',actual)
verify((tests10,hits10,pairtests10,pairhits10)==(3433851,215,3441,6),'search totals')
print('PASS short sets and two ten-account alternatives.')
if '--all-subsets' in sys.argv:print('PASS 28,507 exact sets. 5,852 omit at least one shortest-set member.')
else:print('For all sizes run again with --all-subsets (more time and memory).')
for z in U10:
    order=list(map(int,z['offer_order'].split()))
    n,p=int(z['filings']),int(z['priced'])
    verify(len(order)==n and sorted(order)==list(range(1-n+p,p+1)),'filing map')
    verify(sum(i==v for i,v in enumerate(order,1))==int(z['same_position']),'row order')
    if z['case_ref'].startswith('C'):
        verify(n==p and z['selected_in_offers']=='yes' and z['selected_same_position']=='no','comparison role')
    else:
        ref,=[x for x in R9.values() if x['label'].replace(' ','_')==z['case_ref']]
        verify(int(ref['offer_rows'])==p==n-1 and z['selected_in_offers']=='no' and z['selected_same_position']=='unknown','blank retained')
C10=[z for z in U10 if z['case_ref'].startswith('C')]
verify(len(C10)==5 and sum(int(z['filings'])for z in C10)==21 and sum(int(z['same_position'])for z in C10)==2,'position controls')
print('PASS supplied permutations, two blank rows left unassigned. Source names are outside this extract.')

# Three distinct financial quantities: contract comparison, progress components, ledger movements.
P11=keyed('progress')
verify(P11.keys()==R9.keys(),'same six projects')
for k,z in P11.items():
    parse=datetime.date.fromisoformat
    s,e,t=map(parse,(z['start'],z['end'],z['delivered']))
    verify((e-s).days+1==int(z['term_days']) and max(0,(t-e).days)==int(z['late_days']or 0),'date interval')
    verify(z['signed']==R9[k]['contract_date'] and int(z['contract_satang'])==v9(k,'contract'),'agreement anchor')
    verify((z['end']!=z['dga_end'])==(k==pk),'one end-date mismatch')
    shown,rest,total=[int(z[a+'_satang']or 0)for a in ('shown','other','contract')]
    verify(shown+rest==total,'chart arithmetic')
    if z['chart']=='no_recorded_disbursement':
        verify(not z['shown_satang'] and not z['progress_pct'] and k=='66037298094','text label retained')
    else:
        from decimal import Decimal
        verify(abs(Decimal(shown)*100/total-Decimal(z['progress_pct']))<Decimal('.005'),'bar rounding')
    verify(v9(k,'dga')-shown==(v9(k,'dga')-total)+rest,'difference partition')
def rest11(k):return int(P11[k]['other_satang'])
def value11(k):return int(P11[k]['shown_satang'])
def rate11(k):return (v9(k,'contract')+500)//1000
verify(rate11(by)*33==rest11(by)==32324820 and (v9(by,'contract')*33+500)//1000==32324830,'Bua Yai, round each day')
verify(rate11(bp)*137==186195193 and rest11(bp)==135908859,'Ban Phue nonmatch')
verify(rest11(bp)==sept10('other_guarantees','debit'),'office debit')
verify(rate11('62087576777')*28==rest11('62087576777') and int(P11['62087576777']['late_days'])==29,'one-day discrepancy in comparison')
records11=table('office_trace')
ledger11={(x['unit'],x['period'],x['ledger_item']):x for x in records11}
verify(len(records11)==len(ledger11)==72,'office trace scope')
for key11,z in ledger11.items():
    name=key11[-1]
    vals=[z[x+'_satang']for x in ('opening','debit','credit','closing')]
    verify(z['source'].startswith('https://www.excise.go.th/') and z['file_sha256']==L9[key11[:2]]['file_sha256'],'office source')
    if z['observed']=='false':
        verify(not any(vals)and key11==('Udon','2021-10','other_fines'),'absent means blank')
        continue
    a,d,c,b=map(int,vals)
    sign=1 if name in ('construction','other_asset')else -1
    verify(sign*a+d-c==sign*b,'trial balance')
def entry11(u,m,n,f):return int(ledger11[u,m,n][f+'_satang'])
verify(entry11('Khorat','2019-11','other_fines','credit')==rest11(by),'balance sheet cross-check')
verify(sum(int(v['credit_satang'])for (u,m,n),v in ledger11.items()if u=='Khorat' and n=='other_fines')==186764820,'annual check')
verify(entry11('Udon','2022-09','other_fines','credit')==292500000!=rest11(bp),'different ledger item')
transfer11=[z for z in records11 if z['ledger_item']=='capital_transfer']
base11=entry11('Udon','2021-10','construction','opening')-entry11('Udon','2021-10','other_asset','opening')
gross11=sum(int(z['credit_satang']) for z in transfer11)
verify(len(transfer11)==12 and gross11==1131784624 and base11+gross11==v9(bp,'contract'),'gross transfers identity')
verify(base11+gross11-rest11(bp)==value11(bp),'displayed component')
verify(gross11-entry11('Udon','2022-09','capital_transfer','closing')==303746466,'closing substitution misses')
docs11=table('attachment_checks')
doc11={x['item']:x for x in docs11}
verify(len(docs11)==len(doc11)==10 and len(set(x['sha256']for x in docs11))==9,'attachment counts')
verify(doc11['draft_tor']['sha256']==doc11['car_tor']['sha256']!=doc11['egp_scope']['sha256'],'shared document')
verify([x['subject']for x in docs11[:7]]==['toner']*3+['vehicles']+['toner']*3,'review labels')
verify(sum(int(x['minimal']) for x in limits11.values())==1065 and sum(int(x['single_direction'])for x in limits11.values())==6,'minimal table')
print('PASS 6 progress charts, 72 office rows, 10 attachment observations. Public snapshots do not authenticate legal or payment history.')


# Stage reconciliation, qualification order and counterfactual price tests.
from fractions import Fraction
from math import lcm
from itertools import combinations
from decimal import Decimal, ROUND_HALF_UP
A12=keyed('stage_check')
O12=keyed('row_order')
verify(A12.keys()==O12.keys()==R9.keys(),'six anchors')
read12=lambda t:list(map(int,t.split()))
for k,z in A12.items():
    dates=[datetime.date.fromisoformat(z[x])for x in ('approval','award_date')]
    verify((dates[1]-dates[0]).days+1==int(z['days_inclusive']),'duration')
    B,V,W=[int(z[x+'_satang'])for x in ('budget','card','printed')]
    verify((V,W,int(z['dga_satang']))==tuple(v9(k,f)for f in ('award','contract','dga')),'monetary stage control')
    verify(V-int(z['award_to_dga_satang'])==W+int(z['price_difference_satang'])==v9(k,'dga'),'gaps')
    verify((100*Decimal(B-V)/B).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)==Decimal(z['display_pct']),'card percentage')
    x=O12[k]
    h,q,e=map(read12,(x['printed_slots'],x['qualified_slots'],x['evaluation_slots']))
    b0=int(x['filing_blank_slot']or 0)
    verify(int(x['filings'])==int(r[k]['listed']) and len(q)==int(r[k]['passed']),'filing coverage')
    verify(len(h)==len(e)==int(x['visible'])==int(R9[k]['offer_rows']),'price coverage')
    verify(sorted(h)==sorted(e)==[i for i in range(1,int(x['filings'])+1)if i!=b0],'same labelled rows')
    verify(q.count(0)==int(bool(b0)) and [i for i in h if i in q]==[v for v in q if v],'filtered order')
    verify(x['confirmed_receipt_links']=='0','unsupported receipt key')
    if b0:
        verify(not z['result_winner_satang'] and not x['selected_visible_slot'] and int(R9[k]['minimum_visible_satang'])>V,'unnamed retained')
    else:verify(int(z['result_winner_satang'])==V and e[-1]==int(x['selected_visible_slot']) and e[-1]in q,'visible winners')
verify(sum(int(x['visible']) for x in O12.values())==19 and sum(sum(bool(i) for i in read12(x['qualified_slots']))for x in O12.values())==18,'visible row totals')
verify(sum(int(z['price_difference_satang'])for z in A12.values()if z['role']=='target')==66054055,'focus only')
print('PASS six award-stage checks and 19 visible evaluations. No assignment of a date-only filing.')
K12=table('k_months');F12=table('k_rules');Z12=table('k_ranges')
indices12={x['month']:x for x in K12};rules12={x['section']:x for x in F12}
verify(len(K12)==len(indices12)==38 and len(F12)==len(rules12)==35 and len(Z12)==140,'indices and formulas')
def factors12(m,b,f):
    weights=[re.fullmatch(r'([A-Z]+)(\d+)',s).groups()for s in f['variable_weights'].split()]
    verify(sum(int(w) for x,w in weights)+int(f['constant'])==100,'weights')
    total=int(f['constant'])*10
    for x,w in weights:
        ratio=int(Fraction(indices12[m][x])*1000/Fraction(indices12[b][x]))
        total+=ratio*int(w)//100
    return total
cells12=set();hits12=Counter()
for t in Z12:
    k,b,f=t['id'],t['base'],t['formula'];p0=P11[k]
    verify(k in (by,bp) and b in (r[k]['submission_date'][:7],p0['signed'][:7]),'index base month')
    verify(t['base_is_submission']==str(int(b==r[k]['submission_date'][:7])),'base role')
    months=[m for m in indices12 if p0['start'][:7]<=m<=p0['delivered'][:7]]
    group={m:factors12(m,b,rules12[f])for m in months}
    values=list(group.values())
    measures=[len(values),min(values),max(values),group[p0['end'][:7]],group[p0['delivered'][:7]],sum(v<960 for v in values),sum(v>1040 for v in values)]
    verify(measures==[int(t[x])for x in ('months','minimum','maximum','due','delivery','below960','above1040')],'component truncation and thresholds')
    narrow=f in ('1','2.1','3.4','3.5')
    verify((t['scope']=='four_types')==narrow,'work codes')
    if narrow or k==bp:verify(min(values)>=960,'downward screen')
    cells12.add((k,b,f));hits12['all']+=len(values)
    if int(t['base_is_submission']):
        hits12['main']+=len(values);hits12['selected']+=narrow*len(values)
        hits12['low']+=measures[5]
verify(len(cells12)==140 and hits12==dict(all=2170,main=1085,selected=124,low=45),'screen size')
print('PASS 2,170 K calculations, 124 primary comparisons in four illustrative work classes.')
L12=table('estimate_lines');Y12=table('quantity_tests')
verify(len(L12)==44 and len(Y12)==18,'estimate and result sizes')
def quantity12(k,mode,step):
    lines=[t for t in L12 if t['id']==k]
    verify(len(lines)==len({t['component'] for t in lines})==22,'estimate rows')
    gross=sum(Fraction(t['quantity'])*int(t['rate_satang'])*Fraction(t['factor']) for t in lines)
    multiplier=Fraction(v9(k,'award'),1)/gross if mode=='award_proportion' else 1
    goal=v9(k,'dga')-v9(k,'contract')
    terms=[]
    for line in lines:
        if line['grid']=='fixed':continue
        scale=1 if line['grid']=='integer' else int(1/Fraction(step))
        cnt=int(Fraction(line['quantity'])*scale)
        price=Fraction(int(line['rate_satang']),scale)
        if mode!='unfactored':price*=Fraction(line['factor'])
        terms.append((cnt,price*multiplier,int(line['component']),scale))
    total=matches=modes=0;first=None
    for p,q in combinations(terms,2):
        (n,a,i,u),(m,b,j,v)=sorted([p,q])
        # Half-up sum rounded to satang only once. For each left quantity,
        # count all right quantities strictly below the upper boundary.
        den=lcm(a.denominator,b.denominator)
        A=2*int(a*den);B=2*int(b*den)
        lower=(2*goal-1)*den;upper=(2*goal+1)*den
        count=0;total+=n*m
        for r0 in range(1,min(n,(upper-1-B)//A)+1):
            left=max(1,(lower-r0*A+B-1)//B);right=min(m,(upper-1-r0*A)//B)
            if right>=left:
                count+=right-left+1
                if first is None:first={i:Fraction(r0,u),j:Fraction(left,v)}
        matches+=count;modes+=int(count>0)
    if k==by and mode=='factored' and Fraction(step)==1:
        verify(first=={9:24,11:123} and matches==1,'whole-unit illustration')
    return [total,matches,modes]
verify(len({(z['id'],z['model'],z['step']) for z in Y12})==18,'distinct quantity scenarios')
for z in Y12:
    expected=[int(z[x]) for x in ('candidate_pairs','matches','distinct_row_pairs')]
    if '--quantities' in sys.argv or z['step']=='1.0':
        verify(quantity12(z['id'],z['model'],z['step'])==expected,'bounded quantities')
print('PASS 18 quantity scenarios' if '--quantities' in sys.argv else 'PASS six whole-unit tests. Use --quantities for all 18.')
print('No fitted quantity, selected formula or administrative date proves a signed change.')


# Dates indicate office accounting periods. Project linkage is a hypothesis.
from itertools import accumulate,product
from functools import lru_cache
C13=keyed('collector_checks')
verify(len(C13)==5 and sum(int(x['recipients']) for x in C13.values())==137,'collection scope')
for k,z in C13.items():
    n=int(z['remaining'])
    verify(int(z['recipients'])-int(z['name_and_date'])==n and int(z['filings'])==int(r[k]['listed']),'residuals')
    if z['that_day']:verify(int(z['that_day'])-int(z['matched_that_day'])==int(z['remaining_same_day']),'day ambiguity')
    if z['role']=='missing':
        verify(z['selected_in_collectors']=='1' and z['selected_key_in_offers']==z['selected_in_filers']=='0' and O12[k]['filing_blank_slot']=='1','absent link')
verify([C13[k]['remaining_same_day']for k in ('62087576777','66037298094')]==['3','5'],'distinct examples')
verify(C13['65087251464']['selected_in_collectors']=='0' and C13['65087251464']['selected_in_filers']=='1','group comparison')
print('PASS 137 document recipients across five records. No missing name inferred.')
def balance13(z,field):
    return int(z[field+'_satang'])*{'debit':1,'credit':-1,'zero':0}[z[field+'_side']]
inputs13=table('stage_inputs')
X13={(t['id'],t['period'],t['item']):t for t in inputs13}
verify(len(inputs13)==len(X13)==55,'distinct period rows')
for z in inputs13:
    verify(balance13(z,'opening')+int(z['debit_satang'])-int(z['credit_satang'])==balance13(z,'closing') and z['source'].startswith('https://www.excise.go.th/'),'period roll forward')
blocks13=table('stage_blocks');order13=keyed('stage_order')
def observe13(k,z):
    m=z['period']
    def get(f,n):return int(X13[k,m,n][f+'_satang'])
    if z['basis']=='structures_clear_D':return get('debit','structures_clearing')
    if z['basis']=='wip_D':return get('debit','construction')
    if z['basis']=='opening_wip_less_other_asset_less_Aug_D':
        return get('opening','construction')-get('opening','other_assets')-int(X13[k,'2021-08','construction']['debit_satang'])
    if z['basis']=='investment_C_abs_less_guarantees_D':return get('credit','investment')-get('debit','other_guarantees')
    verify(z['basis']=='investment_C_abs','credit magnitude')
    return get('credit','investment')
def stage_assign13(weights,goals):
    # Distinct stage numbers, unordered within each group. No permutation
    # multiplier for stages in the same group.
    n=len(weights);full=(1<<n)-1
    sums=[0]
    for w in weights:sums+=[t+w for t in sums]
    @lru_cache(None)
    def f(i,mask):
        if i==len(goals):return int(mask==0)
        total=0;sub=mask
        while sub:
            if sums[sub]==goals[i] and bool(sub&(1<<(n-1)))==(i==len(goals)-1):
                total+=f(i+1,mask^sub)
            sub=(sub-1)&mask
        return total
    return f(0,full)
for k,ref in order13.items():
    weights=read12(ref['weights_pct'].replace('%',''))
    verify(ref['draft_digest']==S9[k]['source_sha256'] and weights==read12(S9[k]['weights'].replace('%','')),'draft')
    timeline=[x for x in blocks13 if x['id']==k]
    obs=[observe13(k,x)for x in timeline]
    verify(obs==[int(x['observed_satang'])for x in timeline],'office rows')
    gap=int(A12[k]['price_difference_satang']);earlier=int(A12[k]['award_to_dga_satang'])
    pct=v9(k,'award')//100
    def test13(mode):
        n=len(obs);hits=[]
        for i,j in product(range(n),range(n) if gap else [-1]):
            adj=[(earlier if t==i else 0)+(gap if t==j else 0)for t in range(n)]
            def net(g):return [(9*g+5)//10,g-(g+5)//10,g-g//10,9*g//10,g][mode]
            choices=[[a for a in range(1,101)if net(a*pct-h)==v]for v,h in zip(obs,adj)]
            for ans in product(*choices):
                if sum(ans)==100:hits.append((i+1,j+1,list(ans),adj))
        return hits
    options=test13(0 if k==bp else 4)
    verify(len(options)==1 and ref['placements_fitting']=='1' and int(ref['placement_tests'])==len(obs)**(2 if gap else 1),'whole placement')
    i,j,portions,rest=options[0]
    verify(i==int(ref['award_difference_block'])and j==int(ref['portal_difference_block']or 0) and portions==read12(ref['blocks_pct'].replace('%','')),'chosen amounts')
    if k==bp:verify(not any(test13(m) for m in (1,2,3,4)),'other rounding conventions')
    verify([w*pct-h for w,h in zip(portions,rest)]==[int(x['implied_gross_satang'])for x in timeline],'gross amounts')
    verify(sum(int(x['implied_gross_satang'])for x in timeline)==v9(k,'contract'),'posted total')
    xset=set(accumulate(weights));yset=set(accumulate(portions))
    verify(sorted(yset-xset)==read12(ref['missing_boundaries_pct'].replace('%','')) and sorted(xset&yset)==list(accumulate(read12(ref['finest_pooled_pct'].replace('%','')))),'common boundaries')
    verify(stage_assign13(weights,portions)==int(ref['last_stage_in_last_block_count']),'assignment count')
print('PASS 55 office rows, 23 observations, placement and schedule checks. No contract-specific journal inferred.')
D13=table('direction_checks');N13=table('nearby');W13=table('whole_fits')
verify((len(D13),len(N13),len(W13))==(18,36,5),'sensitivity scope')
def check13(z):
    k=z['id'];model=z['model'];step=Fraction(z['step']);target=int(A12[k]['price_difference_satang'])
    lines=[v for v in L12 if v['id']==k]
    gross=sum(Fraction(v['quantity'])*int(v['rate_satang'])*Fraction(v['factor']) for v in lines)
    mul=Fraction(v9(k,'award'),1)/gross if model=='award_proportion' else 1
    terms=[]
    for v in lines:
        if v['grid']=='fixed':continue
        u=1 if v['grid']=='integer' else step
        a=mul*int(v['rate_satang'])*u*(1 if model=='unfactored' else Fraction(v['factor']))
        terms.append((int(Fraction(v['quantity'])/u),a,int(v['component'])))
    radius=100000 if step==1 else 100
    dist=Counter();mixed=orders=total=0;cases=set()
    for m1,m2 in combinations(terms,2):
        (n,a,i),(m,b,j)=sorted([m1,m2]);total+=n*m
        den=lcm(a.denominator,b.denominator)
        A=int(den*a);B=int(den*b)
        # Fix one quantity. Bound the second for each of three sign patterns.
        for direction in (0,1,2):
            size=radius if direction==0 else 0
            multiplier=1 if direction!=2 else -1
            lower=(2*(target-size)-1)*den;upper=(2*(target+size)+1)*den
            hits=0
            for x in range(1,n+1):
                px=2*x*A*multiplier
                if direction==1:
                    lo=max(1,(px-upper)//(2*B)+1);hi=min(m,(px-lower)//(2*B))
                else:
                    lo=max(1,(lower-px-1)//(2*B)+1);hi=min(m,(upper-px-1)//(2*B))
                if hi<lo:continue
                if direction:
                    hits+=hi-lo+1
                    if step==1:
                        for y in range(lo,hi+1):cases.add((i,x,j,y)if direction==1 else (j,y,i,x))
                else:
                    for y in range(lo,hi+1):
                        val=(px+2*y*B+den)//(2*den)-target
                        dist[val]+=1
                        if val==0 and step==1:cases.add((i,x,j,y))
            if direction:mixed+=hits;orders+=int(hits>0)
    verify([dist[0],mixed,orders,mixed+dist[0],total*3]==[int(z[k])for k in ('reductions','mixed','mixed_line_orders','all_directions','all_candidates')],'signed quantities')
    if step==1 and model=='factored'and k==by:
        verify(cases=={tuple(int(t[q]) for q in ('reduce_line','reduce_qty','second_line','second_qty'))for t in W13},'whole-unit fits')
    for t in N13:
        if (t['id'],t['step'],t['model'])!=(k,z['step'],model):continue
        w,u=int(t['radius_satang']),int(t['interval_satang'])
        vals=[dist[a]for a in range(-w,w+1,u)if a]
        verify([len(vals),vals.count(0),vals.count(1),sum(x>1 for x in vals),max(vals),dist[-u],dist[u],dist[0]]==[int(t[j])for j in ('other_targets','no_fit','one_fit','several_fits','max_fits','lower_adjacent','upper_adjacent','observed_fits')],'alternative amounts')
for z in D13:
    if z['step']=='1.0' or '--controls' in sys.argv:check13(z)
print('PASS all 18 direction and 36 neighborhood panels' if '--controls' in sys.argv else 'PASS whole-unit direction and nearby amount tests. Add --controls for finer grids.')


# Four archived contract records, preserved filing roles and incomplete publication.
def review14():
    from itertools import product
    from collections import Counter
    from functools import lru_cache
    fields=keyed('contract_fields')
    roles=keyed('archived_roles')
    slots=table('archived_slots')
    manifest=table('source_files')
    coverage=table('archive_coverage')
    verify(len(manifest)==len({t['object_name']for t in manifest})==20,'ACT file scope')
    verify(all(re.fullmatch('[a-f0-9]{64}',t['sha256'])and int(t['first_record'])>0 for t in manifest),'ACT source metadata')
    sa='62087576777'
    verify(set(fields)==set(roles)=={sa,by,bp,ph},'ACT sample')
    for k,z in fields.items():
        gov=int(z['act_gov_satang'])
        d=int(z['dga_precise_satang']);p=int(z['print_satang']);a=int(z['act_i0_satang'])
        verify(all(z[q+'_match']=='yes' for q in ('control','reference','date','seller_key')),'contract links')
        verify(d==v9(k,'dga')==int(z['act_current_satang']) and p==v9(k,'contract'),'reference amounts')
        verify(gov==int(z['act_winner_satang'])==int(z['act_summary_satang']),'archive summary and winner')
        verify(gov-d==(35 if k==bp else 0) and a==(d if k==bp else p),'archived precision and amount')
        verify(a-p==(57461372 if k==bp else 0) and d-a==(8592683 if k==by else 0),'source-level partition')
        verify(z['pull_utc']==('2022-04-03T20:07:52.234Z' if k==bp else ''),'capture metadata')
        t=roles[k]
        verify(int(t['s0_named'])==int(r[k]['listed']) and int(t['e0_named'])==int(r[k]['passed']),'role counts')
        verify(t['shown_now']==O12[k]['visible'] and t['print_order']==O12[k]['printed_slots'],'prior record')
        verify(int(t['flat_named'])==(0 if k==bp else int(t['s0_named'])) and int(t['flat_rows'])==(2 if k==bp else int(t['s0_named'])),'flat export limitation')
    verify(len(slots)==8 and len({t['archived_filing']for t in slots})==8 and roles[sa]['flat_copies']=='2','deduplicated set')
    fq=sorted(slots,key=lambda z:int(z['archived_qualification']))
    fp=sorted([z for z in slots if z['printed_offer']],key=lambda z:int(z['printed_offer']))
    verify([int(z['archived_filing']) for z in fq]==read12(roles[sa]['qualification_order']) and [int(z['archived_filing']) for z in fp]==read12(roles[sa]['print_order']),'order')
    verify({z['filed'] for z in slots}=={r[sa]['submission_date']} and all(z['same_collection']=='yes' for z in slots),'filing dates')
    verify([z['archived_filing'] for z in slots if z['current_name']=='absent']==[roles[sa]['s0_selected_position']]==['1'],'archive only')
    verify(Counter(z['key_support']for z in slots)==dict(contract=1,offer=5,label_only=2),'opaque key check')
    verify(len(coverage)==7 and sum(int(z['matches']) for z in coverage)==0 and sum(int(z['files'])for z in coverage if z['scope']=='partition')==27,'toner partitions')
    verify([int(z['files'])for z in coverage if z['scope']=='full_inventory']==[5130],'submission search inventory')
    print('PASS archived field comparisons, named Sa Kaeo register and scope limits. No native receipt link.')
    # Compute eligible grouped stage weights, with no reported contract totals in the solver.
    def fit(award,weights,obs,retention):
        def gross_set(a):
            if not retention:return [a]
            return [v for v in range((10*a-5+8)//9,(10*a+4)//9+1) if (v*9+5)//10==a]
        sizes=len(weights)
        # Assign each labeled installment to a group, caching a compressed residual mask.
        pool=range(1<<sizes)
        subs=[sum(v for i,v in enumerate(weights) if mask&(1<<i)) for mask in pool]
        results=[]
        for gs in product(*(gross_set(a)for a in obs)):
            @lru_cache(None)
            def count(j,m):
                if j==len(gs):return Counter({():1}) if not m else Counter()
                out=Counter()
                part=m
                while part:
                    if (bool(part&1<<(sizes-1))==(j==len(gs)-1) and subs[part]*award//100>=gs[j] and (m^part).bit_count()>=len(gs)-j-1):
                        for rest,n in count(j+1,m^part).items():out[(subs[part],)+rest]+=n
                    part=(part-1)&m
                return out
            for shares,number in count(0,(1<<sizes)-1).items():
                cuts=[v*award//100-w for v,w in zip(shares,gs) if v*award//100>w]
                results.append((shares,number,sum(gs),len(cuts),award-cuts[0],award-cuts[-1],sum(gs[:2])))
        return results
    candidates=table('candidate_prices')
    verify(len(candidates)==10,'candidate record count')
    for k in (by,bp,ph):
        obs=[observe13(k,t) for t in blocks13 if t['id']==k]
        weights=read12(S9[k]['weights'].replace('%',''))
        res=fit(int(A12[k]['card_satang']),weights,obs,k==bp)
        enc=[]
        for s,n,total,nc,a,b,v in res:
            ok=int(v==int(X13[k,'2021-10','construction']['opening_satang'])) if k==bp else ''
            enc.append((s,n,total,nc,a,b,int(total==v9(k,'contract')),int(a==v9(k,'dga')),ok))
        actual=[(tuple(read12(z['percent_sequence'].replace('%',''))),*(int(z[j]) if z[j] else '' for j in ('assignments','modeled_total_satang','reductions','after_first_satang','after_last_satang','printed_agrees','dga_first_agrees','opening_agrees')))for z in candidates if z['id']==k]
        verify(sorted(enc)==sorted(actual),'retrospective withheld amount reconstruction')
    roll=table('opening_pairs')
    verify(len(roll)==12 and len({z['period']for z in roll})==12,'monthly pair scope')
    for j,z in enumerate(roll):
        m=z['period']
        verify(z['regular_credit_satang']==ledger11['Udon',m,'guarantees']['credit_satang'],'monthly credits')
        verify(z['debit_satang']==ledger11['Udon',m,'guarantees']['debit_satang'],'monthly debits')
        if not j:
            verify(not z['asset_rise_satang']and not z['guarantee_rise_satang'],'missing predecessor');continue
        prev=roll[j-1]['period']
        for f,l in [('asset_rise_satang','other_asset'),('guarantee_rise_satang','guarantees')]:
            verify(int(z[f])==entry11('Udon',m,l,'opening')-entry11('Udon',prev,l,'closing'),'opening changes')
        verify(z['asset_rise_satang']==z['guarantee_rise_satang'],'opposite sides')
    paired=sum(int(z['asset_rise_satang']or 0)for z in roll)
    verify(paired==82262863 and paired+sum(int(z['regular_credit_satang'])for z in roll)+entry11('Udon','2021-10','other_asset','opening')==int(roll[-1]['debit_satang'])==rest11(bp),'guarantee bridge')
    print('PASS ten amount reconstructions and five paired opening changes. Input selection was retrospective.')
review14()



# Optional offline comparison. The ordinary snapshot checks need no ACT files.
def check_local_act14():
    import ast, csv, io, re
    from collections import Counter, defaultdict
    from datetime import date
    from decimal import Decimal
    from hashlib import sha256
    from pathlib import Path

    def require(condition):
        if not condition:
            raise ValueError

    def iso(value):
        day, month, year = map(int, value.strip().split('/'))
        return date(year - 543, month, day).isoformat()

    def satang(value):
        amount = Decimal(str(value).replace(',', '')) * 100
        require(amount == int(amount))
        return int(amount)

    def extract(ref):
        # Parse the same bytes that passed the pinned SHA-256 check. CSV
        # ordinals count data records, including fields with embedded newlines.
        name = ref['object_name']
        require(re.fullmatch(r'act_[a-z_]+_[0-9]{4}_split_[0-9]+\.csv', name))
        path = folder / name
        require(path.is_file() and not path.is_symlink() and path.stat().st_size < 64 * 1024**2)
        raw = path.read_bytes()
        require(sha256(raw).hexdigest() == ref['sha256'])
        first, count = int(ref['first_record']), int(ref['record_count'])
        keep = {
            '001': ('is_cost', 'change_contracts', 'sum_price_agree', 'gov_contracts'),
            '002': ('dept_name', 'source', 'sum_winner_price', 'documents'),
            '006': ('price', 'company_id', 'name', 'contract_date', 'contract_no'),
        }.get(ref['dataset'][-3:])
        rows = []
        with io.TextIOWrapper(io.BytesIO(raw), encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream)
            for number, row in enumerate(reader, 1):
                if row.get('project_id', row.get('document_id')) != ref['id']:
                    continue
                require(number == first + len(rows) and None not in row and None not in row.values())
                # The two pairs of duplicate registers require whole-row equality.
                rows.append({k: row[k] for k in keep} if keep else row)
        require(len(rows) == count > 0)
        return rows

    def check_project(project, fields):
        groups = records[project]
        [[doc]], [[winner]], [[combined]] = (groups[t] for t in ('002', '006', '001'))
        require(doc['dept_name'] == 'กรมสรรพสามิต' and doc['source'] == 'govspending')
        require(combined['is_cost'] == 'False' and not combined['change_contracts'])
        # Only the exact matching records of the pinned objects reach literal_eval.
        contract, = ast.literal_eval(combined['gov_contracts'])
        parts = [p for p in ast.literal_eval(doc['documents']) if p.get('announceType')]
        nested = {p['announceType']: p for p in parts}
        require(len(parts) == len(nested) == 4)
        [info], collectors, filers, qualified = (
            nested[t]['information']['data'] for t in ('I0', 'R0', 'S0', 'E0'))
        def field(prefix):
            value, = [v for k, v in info.items() if ''.join(k.split()).startswith(prefix)]
            require(value)
            return value

        seller, key = field('ชื่อผู้ขาย'), field('เลขประจำ')
        require(key == winner['company_id'] == contract['winner_tin'])
        require(field('เลขที่') == winner['contract_no'] == contract['contract_no'])
        require(iso(field('วันที่')) == winner['contract_date'] == signed[project])
        require(nested['I0'].get('pullDate', '') == fields['pull_utc'])
        statuses = {'ส่งงานครบถ้วน': 'delivery_complete', 'ส่งงานตามกำหนด': 'on_schedule',
                    'จัดทำสัญญา/ PO แล้ว': 'contract_or_po'}
        require(statuses[info['สถานะสัญญา']] == fields['act_i0_status'])
        amounts = dict(summary=doc['sum_winner_price'], winner=winner['price'],
                       gov=contract['price_agree'], i0=info['จำนวนเงิน'])
        for kind, value in amounts.items():
            require(satang(value) == int(fields['act_' + kind + '_satang']))
        require(satang(combined['sum_price_agree']) == satang(contract['price_agree']))

        role = roles[project]
        names = [x['ชื่อผู้ยื่นเอกสาร'] for x in filers]
        require(all(names) and len(set(names)) == len(names))
        qualified_name = 'ชื่อผู้ผ่านการพิจารณาคุณสมบัติและเทคนิค'
        order = [names.index(x[qualified_name]) + 1 for x in qualified]
        require(order == list(map(int, role['qualification_order'].split())))
        collected = Counter((x['ชื่อผู้ขอรับ/ซื้อเอกสาร'], x['วันที่รับ/ซื้อเอกสาร']) for x in collectors)
        for name, row in zip(names, filers):
            require(collected[name, row['วันที่รับ/ซื้อเอกสาร']] == 1)
            require(iso(row['วันที่ยื่นเอกสาร']) == filed[project])
        copies = groups['007']
        bids = copies[0]
        counts = dict(collector_count=len(collectors), s0_named=len(names), e0_named=len(order),
                      s0_selected_position=names.index(seller) + 1, flat_copies=len(copies),
                      flat_rows=len(bids), flat_named=sum(bool(x['name']) for x in bids),
                      flat_company_keys=sum(bool(x['company_id']) for x in bids))
        require(all(int(role[k]) == n for k, n in counts.items()))
        if project != sa:
            return

        purchases, other = groups['004']
        passed, = groups['005']
        require(purchases == other and len(copies) == 2 and bids == copies[1])
        def by_key(rows, size):
            index = {x['company_id']: x for x in rows}
            require('' not in index and len(rows) == len(index) == size)
            return index
        buyers = by_key(purchases, 32)
        submissions = by_key(bids, 8)
        eligible = by_key(passed, 8)
        require(submissions.keys() == eligible.keys() <= buyers.keys())
        require(key == next(iter(submissions)) == next(iter(eligible)))
        require(names[0] == seller == qualified[0][qualified_name])
        require(bids[0]['name'] == winner['name'] and bids[0]['buydoc_date'] == '2019-09-01')
        require([list(submissions).index(k) + 1 for k in eligible] == order)
        require(len(slots) == len(filers) == len(qualified) == 8)
        for position, (tag, bid) in enumerate(submissions.items(), 1):
            rank = list(eligible).index(tag) + 1
            buyer, passed_row, slot = buyers[tag], eligible[tag], slots[position - 1]
            require(slot['id'] == sa and position == int(slot['archived_filing']))
            require(rank == int(slot['archived_qualification']) and slot['same_collection'] == 'yes')
            require(bid['type'] == 'ข้อมูลรายชื่อผู้ยื่นเอกสาร' and buyer['name'] == bid['name'])
            require(names[position - 1] == passed_row['name'] == qualified[rank - 1][qualified_name])
            require(buyer['buydoc_date'] == bid['buydoc_date'] == passed_row['buydoc_date']
                    == iso(filers[position - 1]['วันที่รับ/ซื้อเอกสาร'])
                    == iso(qualified[rank - 1]['วันที่รับซื้อเอกสาร']))
            require(bid['submit_date'] == iso(passed_row['submit_date']) == filed[sa] == slot['filed']
                    == iso(qualified[rank - 1]['วันที่ยื่นเอกสาร']))
            # Only key shape and ACT seller membership are testable here.
            require(bool(re.fullmatch('[0-9]{13}', tag)) == (slot['key_support'] != 'label_only'))
            require((tag == key) == (slot['key_support'] == 'contract'))

    previous = csv.field_size_limit()
    phase = 'arguments'
    try:
        args = sys.argv[1:]
        require(args.count('--act-dir') == 1)
        target = args[args.index('--act-dir') + 1]
        require(target and not target.startswith('--'))
        folder = Path(target)
        phase = 'source inventory'
        refs = table('source_files')
        require(len(refs) == len({r['object_name'] for r in refs}) == 20)
        records = defaultdict(lambda: defaultdict(list))
        csv.field_size_limit(50_000_000)
        for n, ref in enumerate(refs, 1):
            phase = 'source file %d of 20 (presence, digest or records)' % n
            records[ref['id']][ref['dataset'][-3:]].append(extract(ref))
        phase = 'ACT fields and registers'
        sa = '62087576777'
        roles = {r['id']: r for r in table('archived_roles')}
        slots = table('archived_slots')
        signed = {r['id']: r['contract_date'] for r in table('report_check')}
        filed = {r['id']: r['submission_date'] for r in table('registers')}
        contracts = table('contract_fields')
        require(len(contracts) == len(records) == 4 and sa in records)
        require({r['id'] for r in contracts} == set(roles) == set(records))
        for row in contracts:
            check_project(row['id'], row)
    except Exception:
        raise SystemExit('FAIL optional ACT check at ' + phase + '.') from None
    finally:
        csv.field_size_limit(previous)
    print('PASS 20 pinned ACT files, four archived contracts and Sa Kaeo register links.')
    print('ACT only. No original PDF identifiers, DGA records or submission receipts verified.')

if '--act-dir' in sys.argv[1:]:
    check_local_act14()

# Check each recorded fiscal view before consolidating the cohort.
def reconcile15():
    import csv,hashlib,re,datetime
    from pathlib import Path
    from collections import Counter,defaultdict
    base=Path(__file__).resolve().parent
    def need(x,m):
        if not x:raise ValueError(m)
    def read(k):
        raw=(base/(k+'.csv')).read_bytes()
        need(hashlib.sha256(raw.replace(b'\r\n',b'\n')).hexdigest()==content_hashes[k],k+' content differs')
        rows=list(csv.DictReader(raw.decode('utf-8-sig').splitlines()))
        need(all(None not in r and all(v is not None and not re.search(r'^\s*[-+=@]',v) for v in r.values())for r in rows),k+' cells')
        return rows
    snapshots=read('service_returns');lines=read('service_contracts');annual=read('annual_lines')
    sources=read('source_parts');documents=read('source_checks')
    cohort={r['id']:r for r in read('benchmark')}
    actual={(r['id'],r['fy']):r for r in snapshots}
    need(len(cohort)==695 and len(actual)==len(snapshots)==696 and set(actual)=={(k,y)for k,t in cohort.items()for y in t['fy'].split('|')},'coverage')
    files={r['file_key']:r for r in sources}
    need(len(files)==len(sources)==17 and {r['part']for r in sources if r['fy']=='2567'}==set(map(str,range(1,12))),'archive parts')
    U=defaultdict(list);V=defaultdict(list)
    for t in lines:
        p=t['id'],t['fy']
        need(p in actual and t['line_state']==actual[p]['status_label'],'contract status')
        datetime.date.fromisoformat(t['signed']);datetime.date.fromisoformat(t['finish'])
        U[p].append(t)
    for t in annual:
        p=t['id'],t['fy'];f=files[t['file_key']]
        need(p in actual and t['fy']==f['fy'] and f['file_url'].startswith('https://data.go.th/dataset/'),'part reference')
        V[p].append(t)
    need(len(lines)==713 and len(annual)==570,'line populations')
    labels=Counter();states=Counter();total=0;overlap=0;seen=Counter();elapsed=0
    for p,t in actual.items():
        k,y=p;items=U[p];part=V[p];z=int(t['project_satang']);u=sum(int(r['value_satang'])for r in items)
        need(int(cohort[k]['satang'])==z and int(t['line_satang'])==u,'project amount')
        need(len(items)==int(t['components']) and len(part)==int(t['archive_lines']),'multiplicity')
        need(bool(re.fullmatch('[0-9a-f]{64}',t['response_sha256'])) and t['checked_utc'][:10]=='2026-12-27','service locator')
        total+=u;seen[t['status_label']]+=1
        elapsed+=int(t['status_label']=='progress' and max(r['finish']for r in items)<'2026-12-27')
        label='line_sum'
        if u==2*z and z:
            need(Counter(r['role']for r in items)=={'joint':1,'component':2} and sum(int(r['value_satang']) for r in items if r['role']=='joint')==z,'reported composition')
            label='whole_and_parts';overlap+=z
        elif u!=z:
            need(p==('63027145391','2564') and u==39180000,'unreconciled amount')
            label='split_year';overlap+=u
        need(label==t['sum_check'],'addition rule')
        a=Counter((r['signed'],int(r['value_satang']))for r in items)
        c=Counter((r['signed'],int(r['archive_satang']))for r in part)
        state=('same' if a==c else 'different') if c else ('absent' if int(y)<=2567 else 'outside')
        need(t['date_amount']==state,'date and amount multiset')
        if state=='different':need(p==('63027145391','2563'),'unexplained fiscal difference')
        labels[label]+=1;states[state]+=1
    root='63027145391'
    def bag(rows,tag):return Counter((r['signed'],int(r[tag]))for r in rows)
    one,two=(root,'2563'),(root,'2564')
    need(bag(U[one],'value_satang')==bag(V[one]+V[two],'archive_satang') and bag(U[two],'value_satang')==bag(V[two],'archive_satang'),'year overlap')
    need(states=={'same':559,'different':1,'outside':134,'absent':2}and labels=={'line_sum':692,'whole_and_parts':3,'split_year':1},'coverage totals')
    need(seen=={'progress':657,'ended':39}and elapsed==627,'status check')
    need(total==sum(int(t["value_satang"])for t in lines) and total-sum(int(r['satang'])for r in cohort.values())==overlap and overlap>0,'repeated amounts')
    diff={}
    for row in documents:
        need(row['document_url'].startswith(('https://webdev.excise.go.th/','https://www.excise.go.th/'))and re.fullmatch('[a-f0-9]{64}',row['file_sha256']),'source locator')
        if row['period_end']:
            diff[row['id']]=(datetime.date.fromisoformat(row['delivery_view'])-datetime.date.fromisoformat(row['period_end'])).days
    need(len(documents)==5 and diff=={'61067298418':-35,'61077369414':16,'63107292670':-21},'financial cutoff')
    print('PASS 695 projects, 696 service returns, 713 contract entries, 570 annual rows and 5 source locators.')
    print('The difference is caused by adding overlapping rows. No payment or change authority is inferred.')
reconcile15()


def dates16():
    from datetime import date
    from collections import Counter
    from pathlib import Path
    import hashlib,csv,re
    folder=Path(__file__).resolve().parent
    def check(v,detail):
        if not v:raise ValueError(detail)
    def read16(n):
        p=folder/(n+'.csv')
        check(hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()==content_hashes[n],n+' content differs')
        with p.open(encoding='utf8',newline='') as f:
            rec=list(csv.DictReader(f))
        check(all(None not in t and all(v is not None and not re.search(r'^\s*[-+=@]',v) for v in t.values())for t in rec),'unusable field in '+n)
        return rec
    d={t['book_row']:t for t in read16('date_pairs')}
    r=read16('selection_log')
    check(len(d)==len(read16('date_pairs'))==207,'row coverage')
    check({int(t['book_row'])for t in r}==set(range(2,225)) and len(r)==223,'selection rows')
    check(Counter(t['decision']for t in r)=={'anchor':1,'comparison':206,'unmatched':11,'repeated_in_cell':1,'repeated_key':4},'selection status')
    check({t['book_row']for t in r if t['decision'] in ('anchor','comparison')}==d.keys(),'inclusion')
    check(all(t['service_count']==t['annual_count']for t in r),'date-pair counts')
    p=read16('annual_parts')
    check(len(p)==12 and sum(int(t['records'])for t in p)==5585085 and sum(int(t['matched_rows'])for t in p)==211,'annual volumes')
    check(all(re.fullmatch('[0-9a-f]{64}',v['file_digest']) and v['file_url'].startswith('https://data.go.th/dataset/')for v in p),'file digest')
    check(all(1<=int(t['csv_record'])<=int(p[int(t['part'])-1]['records'])for t in d.values()),'locator range')
    check(len({(t['part'],t['csv_record'])for t in d.values()})==207,'unique source positions')
    check(sum(v['part']=='1'for v in d.values())==119,'part one')
    check(all(all(v['annual_'+k]==v['service_'+k] for k in ['signed','end']) for v in d.values()),'annual dates disagree')
    def shift(x,n):
        dt=date.fromisoformat(x)
        return dt.replace(year=dt.year+n).isoformat()
    def pair(v,n):
        return tuple(shift(v['cell_'+k],n)==v['service_'+k] for k in ('signed','end'))
    check(d['94']['role']=='anchor' and pair(d['94'],57)==(True,True),'motivating row')
    others=[t for i,t in d.items()if i!='94']
    check(Counter(pair(t,57)for t in others)=={(True,True):64,(False,True):127,(True,False):7,(False,False):8},'paired comparison')
    check([sum(all(pair(t,n))for t in others)for n in (0,56,58)]==[0,0,0],'placebo years')
    for method,n,c in [('EB',16,7),('SEL',34,27),('SP',155,29),('EM',1,1)]:
        sample=[r for r in others if r['method']==method]
        check(len(sample)==n and sum(all(pair(v,57))for v in sample)==c,'method '+method)
    check(Counter(t['value_comparison']for t in d.values())=={'equal':198,'different':6,'multiple':3},'amount classifications')
    forms=read16('legal_forms');check(len(forms)==2 and all(t['receipt_link']=='unverified'for t in forms),'receipt claims')
    check({t['case_label']:((date.fromisoformat(t['registered'])-date.fromisoformat(t['filing'])).days,(date.fromisoformat(t['registered'])-date.fromisoformat(t['contract'])).days) for t in forms}=={'sa_kaeo':(69,55),'toner':(2,-41)},'chronology')
    files=read16('construction_files')
    check(len(files)==18 and all(t['target_project_matches']=='0' and t['target_control_matches']in ('','0') for t in files),'CoST target checks')
    for k,n in [('contract',4398),('general',4343)]:
        check(sum(int(t['records'])for t in files if t['kind']==k)==n,'CoST data')
    print('PASS 207 date pairs, 12 file counts, 4 method groups, 2 register chronologies and 18 construction-file checks.')
    print('The year experiment changes no stored dates. Source retrieval, corporate succession and receipt identity require separate evidence.')
dates16()


def source_review17():
    """Recount the published comparisons. The optional file check never downloads records."""
    import csv,hashlib,datetime,json,re,sys
    from pathlib import Path
    from collections import Counter,defaultdict
    base=Path(__file__).resolve().parent
    def require(v,c):
        if not v:raise ValueError(c)
    def dataset(n):
        p=base/(n+'.csv')
        require(hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()==content_hashes[n],n+' content differs')
        with p.open(encoding='utf8',newline='')as f: records=list(csv.DictReader(f))
        require(all(None not in row and None not in row.values() for row in records),n+' shape')
        return records
    x=dataset('monthly_reading');b=dataset('schedule_index');k=dataset('key_checks')
    costs=dataset('cost_bids');parts=dataset('agency_scan')
    ids={v['id']:v for v in dataset('registers')}
    report={v['period']:v for v in b}
    dates={t['book_row']:t for t in dataset('date_pairs')}
    annual={t['part']:t for t in dataset('annual_parts')}
    flow=dataset('selection_log')
    require(len(b)==len(report)==12 and sum(int(r['pages'])for r in b)==61,'monthly files')
    require(all(r['file_url'].startswith('https://www.excise.go.th/') and re.fullmatch('[0-9a-f]{64}',r['file_digest']) for r in b),'buyer source')
    require(len(x)==6 and len(set(t['id']for t in x))==6 and sum(int(t['filings'])for t in x)==15,'six comparisons')
    require(sum(int(ids[r['id']]['passed']) for r in x)==14,'qualification count')
    for r in x:
        v=ids[r['id']];t=dates[r['book_row']]
        require(t['value_comparison']=='equal' and t['method']=='EB'and v['method']=='EB' and v['listed']==r['filings'],'scope')
        require(r['offer_names']==r['selection_names']=='1' and r['same_label']=='yes' and r['separate_prices']=='not_visible','reading')
        require(r['period']==r['schedule_signed'][:7] and int(r['page'])<=int(report[r['period']]['pages']),'source page')
        require(r['reference_link']=='absent' and int(r['reference_occurrences'])>1,'link limits')
    require(sum(v['schedule_signed']==dates[v['book_row']]['service_signed'] for v in x)==2,'date control')
    def gap(v):
        day=datetime.date.fromisoformat
        return (day(v['schedule_signed'])-day(dates[v['book_row']]['service_signed'])).days
    require(all(gap(v)==(0 if v['reading']=='lower' else 1)for v in x),'calendar gap')
    require({v['book_row'] for v in x if v['reading']=='lower'}=={'94','96'},'scan uncertainty')
    require(len(k)==218 and {a['book_row']for a in k}=={a['book_row']for a in flow if a['decision']in('comparison','anchor','unmatched')},'key coverage')
    require(Counter((v['exact'],v['distance_one'])for v in k)=={('yes','0'):201,('yes','1'):6,('no','0'):10,('no','1'):1},'neighbors')
    require(all(int(t['exact']=='yes')==int(t['book_row']in dates)for t in k),'exact baseline')
    require(all(t['same_agreed_amount']=='0' for t in k if t['exact']=='yes'and t['distance_one']=='1'),'other values')
    example,=[t for t in k if t['candidate_status']=='unconfirmed']
    require(example['book_row']=='26' and example['same_agreed_amount']=='1' and sum(a!=b for a,b in zip(example['published_key'],example['candidate_key']))==1,'candidate')
    require(len(parts)==12 and all(annual[q['part']]['file_digest']==q['file_digest'] for q in parts)and sum(int(q['agency_rows'])for q in parts)==1955,'agency coverage')
    require(len(costs)==9 and sum(int(t['records'])for t in costs)==11497 and all(t['target_project_matches']=='0'for t in costs),'construction bidder files')
    print('PASS six monthly comparisons, 15 filing entries, 218 key checks, 12 annual parts and nine CoST bidder files.')
    print('No key corrected. The monthly cells do not authenticate the date-only receipt. Visual transcription requires the scans.')
    if '--fiscal-dir'in sys.argv:
        folder=Path(sys.argv[sys.argv.index('--fiscal-dir')+1])
        found=defaultdict(list)
        for item in parts:
            num=item['part'];p=folder/('2566-cgd-contract-'+num+'.csv');sha=hashlib.sha256()
            with p.open('rb')as f:
                for buf in iter(lambda:f.read(1048576),b''):sha.update(buf)
            require(sha.hexdigest()==item['file_digest'],'annual source differs '+num)
            count=0
            with p.open(encoding='utf-8-sig',newline='')as f:
                rr=csv.reader(f,strict=True);header=next(rr)
                for i,row in enumerate(rr,1):
                    require(len(row)==len(header),'source width')
                    if row[4].strip()=='กรมสรรพสามิต':
                        found[row[1].strip()].append((num,str(i),row[26]));count+=1
            require(count==int(item['agency_rows'])and i==int(annual[num]['records']),'part count')
        require(len(found)==1947 and example['published_key']not in found and len(found[example['candidate_key']])==1 and found[example['candidate_key']][0][:2]==(example['candidate_part'],example['candidate_record']),'alternative key')
        refs=Counter(s[2] for g in found.values() for s in g)
        require(all(len(found[r['id']])==1 and refs[found[r['id']][0][2]]==int(r['reference_occurrences']) for r in x),'contracts')
        require(sum(sum(a!=b for a,b in zip(example['published_key'],z))==1 for z in found)==1,'distance-one search')
        require(refs[found[example['candidate_key']][0][2]]==24,'reference recurrence')
        print('PASS 1,947 agency keys, six references and the row 26 candidate in original annual CSVs. No supplier data emitted.')
source_review17()


def check_positions18():
    import csv,re
    from pathlib import Path
    from collections import Counter
    def load(n):
        with (Path(__file__).parent/(n+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            r=list(csv.DictReader(f))
        verify(all(None not in s and None not in s.values() for s in r),n+' columns')
        return r
    def key(n):
        a=load(n);b={r['id']:r for r in a};verify(len(a)==len(b),n+' distinct');return b
    regs=key('registers');pos=key('position_checks');money=key('hidden_prices')
    verify(pos.keys()==regs.keys() and len(pos)==274,'roster')
    verify(Counter(r['scope']for r in pos.values())=={'single_lot':269,'multiple_lots':3,'unlinked':2},'scope')
    verify({i for i,r in pos.items()if r['scope']=='unlinked'}=={i for i,r in key('followup').items()if r['issue']=='receipt'},'open receipts')
    verify(set(money)=={i for i,r in pos.items()if r['price_test']=='observed'} and len(money)==265,'price checks')
    totals=Counter()
    for i,s in pos.items():
        r=regs[i];n=int(r['listed'])
        verify(all(s[q]==r[q]for q in ('method','listed','passed')),'source fields')
        if s['scope']!='single_lot':
            verify(not s['offer_to_filing'] and not s['marked_slot'] and not s['same_slots'],'unlinked records');continue
        tokens=s['offer_to_filing'].split()
        verify(all(re.fullmatch('F[1-9][0-9]*',token) for token in tokens),'filing labels')
        a=[int(token[1:]) for token in tokens]
        verify(sorted(a)==list(range(1,n+1)),'one-to-one')
        left=sum(t==v for t,v in enumerate(a,1));right=sum(t+v==n+1 for t,v in enumerate(a,1))
        verify((left,right)==(int(s['same_slots']),int(s['reverse_slots'])),'position')
        if n>1:totals.update(rows=n,same=left,reverse=right,complete=int(left==n),zero=int(not left))
        if s['marked_slot']:
            j=int(s['marked_row'])
            verify(1<=j<=n and a[j-1]==int(s['marked_slot']),'marked')
        else:verify(s['price_test']=='no_marker','no marked entry')
        if i not in money:continue
        z=money[i]
        p,c=int(z['marked_offer_satang']),int(z['agreed_satang'])
        verify(s['marked_slot'] and c==int(r['award_satang']) and int(z['n'])==n and z['method']==r['method'] and z['passed']==r['passed'],'agreement')
        verify(p>=c>0 and int(z['same_price'])==int(p==c),'displayed price')
        if n==1:
            verify(z['remaining_min_satang']==z['below_others']=='','singleton');continue
        lower=c<int(z['remaining_min_satang'])
        verify(int(z['below_others'])==int(lower),'masked test')
        totals.update(test=1,below=int(lower),different=int(lower and p!=c))
        if z['method']=='EB' and n==int(z['passed'])==2:
            totals.update(two=1,aligned=int(left==2),changed=int(c!=p))
    verify(totals==dict(rows=955,same=268,reverse=293,complete=54,zero=91,test=245,below=219,different=28,two=42,aligned=12,changed=3),'mask totals')
    docs=load('document_checks');fresh=load('office_refresh')
    verify(len(docs)==14 and sum(t['same_bytes']=='yes'for t in docs)==11 and len({t['digest']for t in docs})==14,'source digests')
    verify({t['id']for t in docs if t['document']=='comparison'}=={k for k,t in money.items()if t['method']=='EB'and t['n']==t['passed']=='2' and t['same_price']=='0'},'notice links')
    verify(len(fresh)==len({v['url']for v in fresh})==27 and sum(int(v['html_matched'])for v in fresh)==16,'office files')
    verify(all(v['http']=='200' and (v['same']=='1')==(v['prior_sha256']==v['current_sha256']) and (v['same']=='1'or(len(v['table_prefix_sha256'])==64 and v['html_matched']==v['html_checked'])) for v in fresh),'refresh checks')
    print('PASS 274 positions reviewed, 249 comparable multi-entry tables, 219 hidden-price contrasts, 14 source records and 27 office refreshes.')
    print('These are comparisons of stored readings. Price order and row position cannot authenticate missing filing links.')
check_positions18()


def amount_replay18(base):
    """Reconstruct from the previously selected office lines and draft percentages.
    Derive fits before looking up any of the three comparison amounts.
    """
    import csv
    from collections import Counter
    from itertools import combinations, product

    def check(ok):
        if not ok:
            raise ValueError("Office amount reconstruction failed")

    def rows(name):
        with (base / (name + '.csv')).open(encoding='utf-8-sig', newline='') as stream:
            return list(csv.DictReader(stream))

    def patterns(weights, count):
        # Last draft stage reserved for the last group. Stage labels with equal
        # weight are exchangeable. Deduplicate again after summing each group.
        if count == 1:
            yield (sum(weights),)
            return
        for size in range(1, len(weights) - count + 2):
            for bundle in set(combinations(weights[:-1], size)):
                left = list(weights)
                for weight in bundle:
                    left.remove(weight)
                for tail in patterns(tuple(left), count - 1):
                    yield (sum(bundle),) + tail

    def fit(gross, schedules):
        # With at least one unchanged block, its gross gives an exact candidate
        # award. Count all such anchors, even when increases are permitted.
        m = len(gross)
        best, mixed = m, m
        candidates, signed = [], []
        for shares in schedules:
            anchors = Counter(100*g//p for g,p in zip(gross, shares) if 100*g % p == 0)
            for award, exact in anchors.items():
                cost = m - exact
                if cost > best or any(award*p % 100 for p in shares):
                    continue
                cuts = tuple(award*p//100 - g for g,p in zip(gross, shares))
                model = (award, shares, cuts)
                if cost < mixed:
                    mixed, signed = cost, []
                if cost == mixed:
                    signed.append(model)
                if min(cuts) < 0:
                    continue
                if cost < best:
                    best, candidates = cost, []
                if cost == best:
                    candidates.append(model)
        # An exact fit is feasible under balanced rounding too. If it or a
        # better one exists, at least one nonfinal block must be unchanged.
        check(best < m-1 and mixed == best and len(candidates) == 1)
        # Round all but last share half up, then put the residual in the last.
        # For unchanged rounded blocks, 100*g-50 <= award*p <= 100*g+49.
        cost_limit = best
        rounded = set()
        for shares in schedules:
            pairs = list(zip(gross[:-1], shares[:-1]))
            floor = max((100*g-50+p-1)//p for g,p in pairs)
            upper = [(100*g+49)//p for g,p in pairs]
            if sum(b < floor for b in upper) > cost_limit:
                continue
            for a in range(floor, max(upper)+1):
                values = [(a*p+50)//100 for p in shares[:-1]]
                values.append(a - sum(values))
                if values[-1] < gross[-1]:
                    continue
                cost = sum(u != v for u,v in zip(values, gross))
                if cost < cost_limit:
                    cost_limit, rounded = cost, set()
                if cost == cost_limit:
                    rounded.add(a)
        check(cost_limit == best and candidates[0][0] in rounded)
        return (candidates[0], best, len(signed), len({v[0] for v in signed}), len(rounded))

    def number(d, item, period, measure):
        return int(d[item, period][measure+'_satang'])

    lines = rows('stage_inputs')
    drafts = {r['id']: tuple(int(w.rstrip('%')) for w in r['weights_pct'].split())
              for r in rows('stage_order')}
    bua, ban, phimai = '61077369414','63107292670','61067298418'
    summary, bounds = [], []
    for key in (bua, ban, phimai):
        local = [r for r in lines if r['id'] == key]
        d = {(r['item'],r['period']): r for r in local}
        check(len(d) == len(local) and sum(drafts[key]) == 100)
        def val(item, period, field):
            return number(d, item, period, field)
        def months(first, end):
            return ['%04d-%02d' % (first + m//12, m%12+1) for m in range(9, end)]
        rate = 90 if key == ban else 100
        if key == ban:
            opening = val('construction','2021-10','opening')
            first = val('construction','2021-08','debit')
            second = opening - val('other_assets','2021-10','opening') - first
            blocks = [('2021-08', first), ('2021-10',second)]
            for period in months(2021,21):
                n = val('investment',period,'credit')
                if period == '2022-09':
                    n -= val('other_guarantees',period,'debit')
                if n:
                    blocks.append((period,n))
        else:
            item, field = ('structures_clearing','debit') if key == bua else ('investment','credit')
            blocks = [(period,val(item,period,field)) for period in months(2018,21)
                      if val(item,period,field)]
            if key == bua:
                blocks.append(('2019-10', val('construction','2019-10','debit')))
        check(blocks == sorted(blocks, key=lambda pair: pair[0]) and min(v for _,v in blocks) > 0)
        # Invert half-up on net to satang without using the known total.
        intervals = [range((100*n-50+rate-1)//rate,(100*n+49)//rate+1) for _,n in blocks]
        raw = list(product(*intervals))
        linked = [g for g in raw if key != ban or sum(g[:2]) == opening]
        check(len(linked) == 1)
        gross = linked[0]
        weights = drafts[key]
        schedules = set(patterns(tuple(sorted(weights[:-1])) + weights[-1:],len(blocks)))
        (a,shares,cuts),cost,mixed,all_a,balanced = fit(gross,schedules)
        changes = [c for c in cuts if c]
        check(sum(gross) == a - sum(cuts) and len(changes) == cost)
        for i,(period,n) in enumerate(blocks):
            bounds.append(dict(id=key,block=i+1,period=period,net_satang=n,
                               low_satang=min(intervals[i]),high_satang=max(intervals[i]),
                               chosen_satang=gross[i],weight_pct=shares[i],cut_satang=cuts[i]))
        summary.append(dict(id=key,blocks=len(blocks),net_pct=rate,raw_vectors=len(raw),
                            opening_vectors=len(linked),low_total_satang=min(map(sum,raw)),
                            high_total_satang=max(map(sum,raw)),best_changed_blocks=cost,
                            best_patterns=1,best_awards=1,award_satang=a,
                            first_satang=a-changes[0],total_satang=sum(gross),
                            award_match='',first_match='',total_match='',
                            patterns_tested=len(schedules),reversed_first_satang=a-changes[-1],
                            mixed_patterns=mixed,mixed_awards=all_a,balanced_awards=balanced))
    # Only now compare these arithmetic predictions with the three displays.
    reference = {r['id']: r for r in rows('stage_check')}
    for result in summary:
        actual = reference[result['id']]
        for name,field in [('award','card'),('first','dga'),('total','printed')]:
            result[name+'_match'] = 'yes' if result[name+'_satang'] == int(actual[field+'_satang']) else 'no'
    return {'amount_replay': summary, 'amount_bounds': bounds}

def verify_amount_replay18():
    import csv
    from pathlib import Path
    base = Path(__file__).resolve().parent
    for name, expected in amount_replay18(base).items():
        with (base / (name + '.csv')).open(encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != list(expected[0]) or list(reader) != [
                    {k:str(v) for k,v in row.items()} for row in expected]:
                raise ValueError('Amount replay mismatch in '+name)
    print('Verified office reconstruction and rounding checks for three projects.')

if __name__ == '__main__':
    verify_amount_replay18()


def compare_names19():
    from pathlib import Path
    from datetime import date
    import csv,hashlib
    from collections import Counter
    def read(name):
        file=Path(__file__).resolve().parent/(name+'.csv')
        with file.open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
        verify(all(None not in x and None not in x.values()for x in rows),name+' structure')
        return rows
    def key(t):return (t['fy'],t['part'],t['source_row'])
    parts=read('fiscal_review');t=read('form_timing');ref=read('service_sample')
    cuts={r['case_label']:r for r in read('legal_forms')}
    counts={(r['fy'],r['part']):int(r['records'])for r in parts}
    verify(len(parts)==len(counts)==31 and sum(counts.values())==14572799 and sum(int(q['other_year'])for q in parts)==39,'year counts')
    verify(all(q['url'].startswith('https://data.go.th/dataset/') and len(q['digest'])==64 for q in parts),'source coverage')
    fs={x['file_url']:x['file_digest']for x in read('annual_parts')}
    verify({q['url']:q['digest']for q in parts if q['fy']=='2566'}==fs,'annual pins')
    by={key(r):r for r in ref if r['role']!='amount_recheck'}
    verify(len(t)==len(by)==178 and set(by)==set(map(key,t)) and len(ref)==180,'line coverage')
    verify(len(set(q['project_tag'] for q in t))==174,'tag coverage')
    hist=Counter();exceptions=[]
    for r in t:
        q=by[key(r)];group=r['case_label'];m=cuts[group]
        verify(q['project_tag']==r['project_tag'] and q['day_amount_hits']=='1' and q['match']=='unique','lookup')
        verify(1<=int(r['source_row'])<=counts[key(r)[:2]] and q['name_agrees']=='yes','source row')
        expected='before' if date.fromisoformat(r['signed'])<date.fromisoformat(m['registered']) else 'after'
        verify(expected==r['timing'] and r['signed']!=m['registered'],'time split')
        verify(r['display_agrees']==q['key_agrees'],'separate number checks')
        if q['key_agrees']=='no':exceptions.append((group,r['form'],r['signed']))
        if r['focal']=='yes':
            verify(q['role']=='focal' and r['signed']==m['contract'] and r['form']==m['reported_key'],'focal contract')
        hist[group,r['form'],expected]+=1
    verify(hist=={('sa_kaeo','former','before'):19,('sa_kaeo','former','after'):2,('sa_kaeo','later','after'):9,('toner','former','before'):47,('toner','former','after'):5,('toner','later','before'):28,('toner','later','after'):68},'date counts')
    verify(exceptions==[('toner','former','2023-03-23')],'exception')
    for g in read('display_groups'):
        same=[r for r in t if all(r[x]==g[x]for x in ('case_label','fy','form'))]
        verify(len(same)==int(g['label_rows']) and sum(r['display_agrees']=='yes' for r in same)==int(g['both']),'group sizes')
        verify(int(g['code_rows'])>=int(g['both'])+int(g['other_corporate_labels']),'display collisions')
    prev={r['digest'] for r in read('document_checks')if r['document']=='detail'}
    verify({r['digest'] for r in ref if r['role']in ('amount_recheck','focal')}==prev,'four case responses')
    print('PASS 31 annual sources, 178 contract rows, 174 project-years, 177 exact name and key checks, one unresolved label.')
    print('Counts refer to retained projections. Names and displayed values cannot establish membership or the identity on a receipt.')
compare_names19()


def amount_sensitivity19(base):
    """Retrospective tests on selected office comparisons. All amounts are satang."""
    import csv
    from collections import Counter
    from functools import lru_cache
    from itertools import combinations
    from math import gcd

    def require(condition):
        if not condition:
            raise ValueError('Invalid amount sensitivity input or fit')

    def read(stem):
        with (base / (stem + '.csv')).open(encoding='utf-8-sig', newline='') as file:
            return list(csv.DictReader(file))

    @lru_cache(maxsize=None)
    def schedules(weights, blocks):
        # Reserve the final stage for the final block. Equal weights among
        # preceding stages are exchangeable. Deduplicate ordered block sums.
        if blocks == 1:
            return {(sum(weights),)}
        answer = set()
        for size in range(1, len(weights) - blocks + 2):
            for group in set(combinations(weights[:-1], size)):
                rest = list(weights)
                for item in group:
                    rest.remove(item)
                for tail in schedules(tuple(rest), blocks - 1):
                    answer.add((sum(group),) + tail)
        return answer

    def mask_fit(observed, patterns):
        # No hidden gross is passed. Its position remains in each pattern.
        best, winners = len(observed), []
        for shares in patterns:
            pairs = [(value * 100, shares[i]) for i, value in observed]
            anchors = Counter(v // w for v, w in pairs if v % w == 0)
            for award, same in anchors.items():
                cost = len(pairs) - same
                if cost > best or any(award*w < v for v, w in pairs):
                    continue
                if any(award*w % 100 for w in shares):
                    continue
                if cost < best:
                    best, winners = cost, []
                winners.append((award, shares))
        # At least one unchanged block certifies completeness of anchor search.
        require(best < len(observed))
        return best, winners

    def free_fit(gross):
        # For a fixed award, shares in whole satang must be multiples of
        # 100/gcd(award,100) percentage points. Start every block at its
        # smallest feasible share and allocate slack only to changed blocks.
        n = len(gross)
        awards = {100*g // p for g in gross for p in range(1, 102-n)
                  if 100*g % p == 0}
        best, cases = n, []
        for award in sorted(awards):
            parts = gcd(award, 100)
            unit = award // parts
            minimum = tuple((g + unit - 1) // unit for g in gross)
            slack = parts - sum(minimum)
            if slack < 0:
                continue
            changed = tuple(i for i,g in enumerate(gross) if g % unit)
            cost = len(changed) or int(slack > 0)
            if cost > best:
                continue
            if cost < best:
                best, cases = cost, []
            cases.append((award, unit, minimum, changed, slack))
        require(best < n)
        # Every split of remaining units among already changed blocks is
        # optimal for that award. If none changed but slack remains, use
        # one block. No per-block upper bound beyond the total is required.
        def splits(spare, slots):
            if slots == 1:
                yield (spare,)
            else:
                for k in range(spare+1):
                    for tail in splits(spare-k, slots-1):
                        yield (k,) + tail
        winners = []
        for award, unit, minimum, changed, slack in cases:
            groups = [changed] if changed or not slack else [(i,) for i in range(n)]
            for group in groups:
                for split in (splits(slack, len(group)) if group else [()]):
                    counts = list(minimum)
                    for i, value in zip(group, split):
                        counts[i] += value
                    cuts = tuple(unit*c - g for c,g in zip(counts, gross))
                    require(min(cuts) >= 0 and sum(cuts) == award - sum(gross)
                            and sum(v > 0 for v in cuts) == best)
                    first = award - next((v for v in cuts if v), 0)
                    winners.append((award, first))
        return best, winners

    keys = ('61077369414', '63107292670', '61067298418')
    reference = {r['id']:r for r in read('stage_check')}
    drafts = {r['id']:tuple(int(w[:-1]) for w in r['weights'].split())
              for r in read('drafts')}
    lines = read('amount_bounds')
    require(set(drafts) == set(keys) == {r['id'] for r in lines})
    omissions, relaxation = [], []
    for key in keys:
        blocks = [r for r in lines if r['id'] == key]
        gross = tuple(int(r['chosen_satang']) for r in blocks)
        n = len(blocks)
        require([int(r['block']) for r in blocks] == list(range(1, n+1)))
        require(min(gross) > 0 and min(drafts[key]) > 0 and sum(drafts[key]) == 100)
        patterns = schedules(drafts[key], n)
        for j in range(n):
            shown = tuple((i,g) for i,g in enumerate(gross) if i != j)
            best, fitted = mask_fit(shown, patterns)
            starts = {a for a,p in fitted}
            nominal = {a*p[j]//100 for a,p in fitted}
            target = int(reference[key]['card_satang'])
            truth = gross[j]
            status = ('miss' if truth not in nominal else
                      'sole' if len(nominal) == 1 else 'among_several')
            omissions.append(dict(id=key,block=j+1,period=blocks[j]['period'],
                                  changes_seen=best,best_fits=len(fitted),
                                  awards=len(starts),award_match='yes' if starts == {target} else 'no',
                                  gross_satang=truth,nominal_count=len(nominal),
                                  nominal_satang=' '.join(map(str,sorted(nominal))),
                                  recovery=status))
        best, fitted = free_fit(gross)
        ref = reference[key]
        budget = int(ref['budget_satang'])
        # The budget screen is a sensitivity test applied to the optimum.
        # A surviving fit proves the constrained optimum has the same cost.
        for rule in ('whole_percent', 'within_budget'):
            choices = [(a,f) for a,f in fitted if rule == 'whole_percent' or a <= budget]
            require(bool(choices))
            starts = sorted({a for a,f in choices})
            firsts = {f for a,f in choices}
            dga_awards = sorted({a for a,f in choices if f == int(ref['dga_satang'])})
            relaxation.append(dict(id=key,rule=rule,changes=best,best_fits=len(choices),
                                   awards=len(starts),awards_satang=' '.join(map(str,starts)),
                                   first_values=len(firsts),low_first_satang=min(firsts),
                                   high_first_satang=max(firsts),
                                   dga_fits=sum(f == int(ref['dga_satang']) for a,f in choices),
                                   dga_awards_satang=' '.join(map(str,dga_awards)),
                                   joint_fits=sum(f == int(ref['dga_satang']) and
                                                  a == int(ref['card_satang']) for a,f in choices)))
    return {'amount_relaxation':relaxation, 'amount_omissions':omissions}


def verify_amount_sensitivity19():
    import csv
    from pathlib import Path
    base = Path(__file__).resolve().parent
    for stem, expected in amount_sensitivity19(base).items():
        with (base / (stem + '.csv')).open(encoding='utf-8-sig', newline='') as file:
            data = csv.DictReader(file)
            if data.fieldnames != list(expected[0]) or list(data) != [
                    {k:str(v) for k,v in row.items()} for row in expected]:
                raise ValueError('Amount sensitivity mismatch in ' + stem)
    print('Verified 23 masked amounts and six whole-percentage comparisons.')


if __name__ == '__main__':
    verify_amount_sensitivity19()

def amount_subsets19(base):
    """All non-empty proper subsets of previously derived gross amounts."""
    import csv
    from itertools import combinations
    from collections import defaultdict

    def read(stem):
        with (base / (stem + '.csv')).open(encoding='utf-8-sig', newline='') as file:
            return list(csv.DictReader(file))

    def arrangements(values):
        if not values:
            yield ()
        for i, v in enumerate(values):
            if i and v == values[i-1]:
                continue
            for rest in arrangements(values[:i] + values[i+1:]):
                yield (v,) + rest

    def patterns(weights, n):
        # Pairwise merges generate every partition. Track the group with
        # the last stage separately, then permute the other groups.
        groups = {(tuple(sorted(weights[:-1])), weights[-1])}
        for _ in range(len(weights)-n):
            new = set()
            for before, last in groups:
                for i, u in enumerate(before):
                    other = before[:i] + before[i+1:]
                    new.add((other, u+last))
                    for j, v in enumerate(other):
                        rest = other[:j] + other[j+1:] + (u+v,)
                        new.add((tuple(sorted(rest)),last))
            groups = new
        for before, last in groups:
            for order in arrangements(before):
                yield order + (last,)

    def solutions(gross, weights):
        n = len(gross)
        # Group models by the positions that permit a nonnegative cut
        # and those that match exactly. A hidden value never disqualifies
        # an award. A visible exact match is required to use an anchor.
        models = defaultdict(set)
        for shares in patterns(weights,n):
            pairs = tuple((100*g,p) for g,p in zip(gross,shares))
            for start in {v//p for v,p in pairs if v%p == 0}:
                if any(start*p % 100 for p in shares):
                    continue
                allowed, exact = 0, 0
                for i,(value,p) in enumerate(pairs):
                    if start*p >= value:
                        allowed |= 1 << i
                    if start*p == value:
                        exact |= 1 << i
                models[allowed,exact].add(start)
        for size in range(1,n):
            for hidden in combinations(range(n),size):
                shown = ((1 << n)-1) ^ sum(1 << i for i in hidden)
                best, winners = 0, set()
                for (allowed,exact), starts in models.items():
                    if shown & ~allowed:
                        continue
                    score = bin(shown & exact).count('1')
                    if not score or score < best:
                        continue
                    if score > best:
                        best, winners = score, set()
                    winners.update(starts)
                yield size, winners

    result = []
    bounds = read('amount_bounds')
    drafts = {r['id']:tuple(int(x[:-1]) for x in r['weights'].split()) for r in read('drafts')}
    reference = {r['id']:int(r['card_satang']) for r in read('stage_check')}
    for key in ('61077369414','63107292670','61067298418'):
        gross = tuple(int(r['chosen_satang']) for r in bounds if r['id'] == key)
        n = len(gross)
        if not (1 < n <= len(drafts[key]) and sum(drafts[key]) == 100 and min(gross) > 0):
            raise ValueError('Invalid subset inputs')
        tally = {i:dict(id=key,omitted=i,retained=n-i,subsets=0,sole_match=0,
                        tied_match=0,sole_other=0,tied_other=0,no_anchor=0)
                 for i in range(1,n)}
        for size, winners in solutions(gross, drafts[key]):
            if winners:
                field = ('sole_' if len(winners)==1 else 'tied_')
                field += 'match' if reference[key] in winners else 'other'
            else:
                # No unchanged block is possible. All sufficiently large
                # whole-baht starts can fit with every visible amount reduced.
                field = 'no_anchor'
            tally[size]['subsets'] += 1
            tally[size][field] += 1
        result.extend(tally.values())
    return result


def verify_amount_subsets19():
    import csv
    from pathlib import Path
    base = Path(__file__).resolve().parent
    expected = amount_subsets19(base)
    with (base / 'amount_subsets.csv').open(encoding='utf-8-sig', newline='') as file:
        data = csv.DictReader(file)
        if data.fieldnames != list(expected[0]) or list(data) != [
                {k:str(v) for k,v in row.items()} for row in expected]:
            raise ValueError('Amount subset mismatch')
    print('Verified 762 partial observations of three draft schedules.')


if __name__ == '__main__':
    verify_amount_subsets19()

def evaluate_days20(dates):
    """Take a split to mean 'later' on or after the cut. Examine all possible classifications."""
    from collections import Counter
    from datetime import date,timedelta
    results=[]
    for case,cut in [('toner','2023-05-12'),('sa_kaeo','2019-11-14')]:
        for scope in ('exact','label'):
            for f in ('signed','announced','transaction','scheduled_end'):
                candidates=[t for t in dates if t['case_label']==case and (scope=='label' or t['key_match']=='yes')]
                rows=[t for t in candidates if t[f]]
                observed=sorted({r[f] for r in rows})
                cuts=observed+[(date.fromisoformat(observed[-1])+timedelta(days=1)).isoformat()]
                count=Counter((r[f],r['form'])for r in rows)
                mixed=[v for v in observed if count[v,'former'] and count[v,'later']]
                lower=sum(min(count[v,'former'],count[v,'later'])for v in mixed)
                def bad(r,u):return (r[f]>=u)!=(r['form']=='later')
                scores={u:sum(bad(r,u) for r in rows) for u in cuts}
                changes=min(scores.values())
                good=[i for i,t in enumerate(cuts)if scores[t]==changes]
                known=wrong=tied=0
                for tag in sorted({r['project_tag']for r in rows}):
                    held=[t for t in rows if t['project_tag']==tag]
                    reduced={u:v-sum(bad(r,u)for r in held)for u,v in scores.items()}
                    best=min(reduced.values())
                    lo=min(u for u,v in reduced.items()if v==best)
                    hi=max(u for u,v in reduced.items()if v==best)
                    for t in held:
                        if lo<=t[f]<hi:tied+=1
                        elif bad(t,lo):wrong+=1
                        else:known+=1
                results.append(dict(case_label=case,scope=scope,field=f,available=len(rows),missing=len(candidates)-len(rows),distinct_days=len(observed),mixed_days=len(mixed),date_only_floor=lower,registration_misses=sum(bad(r,cut)for r in rows),min_misses=changes,optimal_splits=len(good),held_correct=known,held_wrong=wrong,held_abstain=tied))
    return results


def check_public20():
    from pathlib import Path
    from collections import Counter
    import csv
    def table20(n):
        with (Path(__file__).parent/(n+'.csv')).open(encoding='utf-8-sig',newline='')as f:r=list(csv.DictReader(f))
        verify(all(None not in x and None not in x.values()for x in r),n+' shape')
        return r
    datefields=table20('date_fields');times=table20('form_timing')
    def index(t):return tuple(t[c] for c in ['fy','part','source_row'])
    base={index(t):t for t in times}
    service={index(t):t for t in table20('service_sample') if t['part']}
    verify(len(datefields)==len(base)==178 and set(map(index,datefields))==set(base),'clock coverage')
    for t in datefields:
        r=base[index(t)];u=service[index(t)]
        verify(all(r[j]==t[j]for j in ('case_label','project_tag','form','signed'))and t['key_match']==u['key_agrees'],'dates and forms')
    verify([{k:str(v)for k,v in t.items()}for t in evaluate_days20(datefields)]==table20('date_rules'),'cut and omission results')
    old=[t for t in datefields if t['case_label']=='toner'and t['form']=='later'and t['signed']<'2023-05-12']
    verify(len(old)==28 and sorted(Counter(t['agency']for t in old).values())==[2,26],'cohort')
    verify({t['project_tag']for t in old if t['scheduled_end']<'2023-05-12'}=={'T68','T74'},'end dates')
    wb=table20('buyer_review');pairs=table20('buyer_pairs')
    verify([int(t['book_row'])for t in wb]==list(range(2,221)),'buyer rows')
    unique=Counter(t['project_tag']for t in wb)
    verify(len(unique)==180 and Counter(unique.values())=={1:151,2:19,3:10},'key multiplicity')
    for t in wb:
        n=unique[t['project_tag']]
        verify(n==int(t['occurrences']) and t['state']==('repeated' if n>1 else 'one'if t['contracts']=='1'else'absent'),'eligibility')
    verify(Counter(t['state']for t in wb)=={'repeated':68,'absent':72,'one':79},'buyer counts')
    agree=[t for t in wb if t['state']=='one'and t['amount']==t['signing']=='same']
    verify(len(agree)==21 and {t['book_row'] for t in agree if t['number']=='different'}=={'14','52','55'},'matching amounts and dates')
    verify({v['project_tag']for v in pairs}=={'T56','T68','T74'}and len(pairs)==3,'document sample')
    for p in pairs:
        tag=p['project_tag'];z,=[r for r in old if r['project_tag']==tag]
        verify(p['service_signed']==z['signed'] and p['service_end']==z['scheduled_end'],'document dates')
        if tag=='T56':
            verify(sum(int(p['lot'+str(j)+'_satang'])for j in range(1,7))==int(p['agreed_satang'])==299620000 and z['announced']<p['award_day']<z['signed'] and p['buyer_form']=='former_label','award_notice')
        else:
            t,=[r for r in agree if r['book_row']==p['locator']]
            verify(t['number']==t['end_day']=='different' and p['buyer_signed']==z['signed']and p['buyer_end']!=z['scheduled_end']and p['buyer_form']=='former_key','workbook')
    verify({t['provenance']for t in table20('buyer_sources')}=={'award_notice','education'},'source list')
    print('PASS 178 contract dates, 16 date comparisons, 219 buyer rows, two workbook keys and a six-lot award total.')
    print('The workbook and district notice require separate source checks. No bidder identity or original price is inferred.')
check_public20()


def amount_choices20(base):
    """Recompute the account-choice tests, using integer satang and public CSVs only."""
    import csv
    from collections import Counter
    from functools import lru_cache
    from hashlib import sha256
    from itertools import combinations, product

    def require(value):
        if not value:
            raise ValueError("Unexpected office input, coverage or fit")

    def read(stem):
        with (base / (stem + '.csv')).open(encoding='utf-8-sig', newline='') as f:
            return list(csv.DictReader(f))

    def months(start, n):
        y, m = map(int, start.split('-'))
        return ['%04d-%02d' % (y+j//12, j%12+1) for j in range(m-1, m-1+n)]

    @lru_cache(None)
    def patterns(weights, n):
        # Reserve the last stage for the last block. Equal weights exchange freely.
        if n == 1:
            return {(sum(weights),)}
        out = set()
        for size in range(1, len(weights)-n+2):
            for group in set(combinations(weights[:-1], size)):
                rest = list(weights)
                for w in group:
                    rest.remove(w)
                for tail in patterns(tuple(rest), n-1):
                    out.add((sum(group),)+tail)
        return out

    bua, ban, phi = '61077369414', '63107292670', '61067298418'
    orders = {r['id']:r for r in read('drafts')}
    ref = {r['id']:r for r in read('stage_check')}
    reports = {(r['unit'], r['period']):r for r in read('office_periods')}
    inputs = {(r['id'], r['item'], r['period']):r for r in read('stage_inputs')}
    table = read('office_choices')
    # This is a projection of area trial balances. It is not a project ledger.
    require(sha256((base/'office_choices.csv').read_bytes().replace(b'\r\n',b'\n')).hexdigest() ==
            'a42f620c1afb75cdf7a9d76ca9164e8d72947f10539209d481801274131b022e')
    summaries, witnesses = [], []
    for uid in (bua, ban, phi):
        office = ban if uid==ban else bua
        unit = 'Udon' if uid==ban else 'Khorat'
        dates = months('2021-10' if uid==ban else '2018-10', 13 if uid==bua else 12)
        matrix = {}
        for row in table:
            if row['id'] != office:
                continue
            require(row['start']==dates[0] and row['line'] not in matrix)
            cells = [row['m%02d_satang'%i] for i in range(1,len(dates)+1)]
            matrix[row['line']] = tuple(int(x) if x else None for x in cells)
        for j, m in enumerate(dates):
            report = reports[unit,m]
            require(report['status']=='present' and report['source'].startswith('https://www.excise.go.th/'))
            for side,field in [('D','debit_satang'),('C','credit_magnitude_satang')]:
                require(matrix['g1211010101'+side][j] == int(report[field]))
            require(sum((v[j] or 0) * (1 if k.endswith('D') else -1) for k,v in matrix.items()) == 0)

        weights = tuple(int(w.rstrip('%')) for w in orders[uid]['weights'].split())
        award = int(ref[uid]['card_satang'])
        dga = int(ref[uid]['dga_satang'])
        printed = int(ref[uid]['printed_satang'])
        limit = 1 if uid==phi else 2
        rate = 90 if uid==ban else 100
        require(sum(weights)==100 and award*rate%10000==0)
        unit_net = award*rate//10000
        opening, fixed = None, ()
        if uid==ban:
            opening = int(inputs[ban,'construction','2021-10']['opening_satang'])
            asset = int(inputs[ban,'other_assets','2021-10']['opening_satang'])
            first = int(inputs[ban,'construction','2021-08']['debit_satang'])
            fixed = (first, opening-asset-first)
            require(matrix['g2112010199D'][-1]==int(inputs[ban,'other_guarantees','2022-09']['debit_satang']))
        schedules = patterns(weights,7+len(fixed))

        @lru_cache(None)
        def possible(signature):
            return [p for p in schedules if sum(x!=y for x,y in zip(p,signature))<=limit]

        @lru_cache(None)
        def model(observed):
            # At the three recorded awards every 1% of nominal net is exact.
            # A nonmultiple must consume at least one of the allowed reductions.
            if sum(observed)>unit_net*100 or sum(x%unit_net!=0 for x in observed)>limit:
                return frozenset()
            signature = tuple(x//unit_net if x%unit_net==0 else -1 for x in observed)
            out = set()
            for shares in possible(signature):
                if any(p*unit_net<x for p,x in zip(shares,observed)):
                    continue
                # Exact inverse of rounding the net half up to one satang.
                ranges = [range((100*x-50+rate-1)//rate, (100*x+49)//rate+1) for x in observed]
                for gross in product(*ranges):
                    if uid==ban and sum(gross[:2])!=opening:
                        continue
                    cuts = tuple(award*p//100-g for p,g in zip(shares,gross))
                    if min(cuts)<0 or sum(c>0 for c in cuts)>limit:
                        continue
                    out.add((award-next((c for c in cuts if c),0),sum(gross)))
            return frozenset(out)

        def paths():
            for key,v in matrix.items():
                if None not in v:
                    yield key, '', '', v
            for j in range(1,len(dates)):
                left = [(k,v[:j]) for k,v in matrix.items() if None not in v[:j]]
                right = [(k,v[j:]) for k,v in matrix.items() if None not in v[j:]]
                for (a,x),(b,y) in product(left,right):
                    if a!=b:
                        yield a,b,dates[j],x+y

        def endings(pairs):
            # Keep all earlier selected movements. Replace only the terminal month.
            key = 'g1205040102D' if uid==bua else 'g4307010104C'
            prefix = matrix[key][:-1]
            require(None not in prefix and sum(bool(x) for x in prefix)==6)
            lines = [(k,v[-1]) for k,v in matrix.items() if v[-1]]
            for a,x in lines:
                if not pairs:
                    yield a,'',dates[-1],prefix+(x,)
                else:
                    for b,y in lines:
                        if x>y:
                            yield a,b,dates[-1],prefix+(x-y,)

        def score(rule, choices, deduction=0):
            n = Counter()
            fits, intermediates, totals, matches = set(),set(),set(),set()
            for a,b,m,v in choices:
                n['trials'] += 1
                if v[-1]<deduction:
                    continue
                if deduction:
                    v = v[:-1]+(v[-1]-deduction,)
                n['nonnegative'] += 1
                if len(v)-v.count(0)!=7:
                    continue
                n['seven'] += 1
                result = model(fixed+tuple(filter(None,v)))
                if not result:
                    continue
                n['fits'] += 1
                fits.add(v)
                if any(first==dga for first,total in result):
                    intermediates.add(v)
                if any(total==printed for first,total in result):
                    totals.add(v)
                if (dga,printed) not in result:
                    continue
                n['both'] += 1
                label = (rule!='path' and rule!='adjusted') or v not in matches or uid!=phi
                matches.add(v)
                if label:
                    witnesses.append(dict(id=uid,rule=rule,line_a=a,line_b=b,change_or_test_month=m,
                        series=' '.join(str(x) for x in v),terminal_satang=v[-1]))
            summaries.append(dict(id=uid,rule=rule,start=dates[0],end=dates[-1],max_cuts=limit,
                deduction_satang=deduction,trials=n['trials'],nonnegative=n['nonnegative'],
                seven_nonzero=n['seven'],draft_fits=n['fits'],both_matches=n['both'],
                draft_series=len(fits),dga_series=len(intermediates),print_series=len(totals),
                both_series=len(matches)))
        score('path',paths())
        if uid==ban:
            score('adjusted',paths(),matrix['g2112010199D'][-1])
        score('single',endings(False))
        score('difference',endings(True))
    return {'amount_choices':summaries,'amount_witnesses':witnesses}


def verify_amount_choices20():
    import csv
    from pathlib import Path
    base = Path(__file__).resolve().parent
    for name,expected in amount_choices20(base).items():
        with (base/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            rows = csv.DictReader(f)
            if rows.fieldnames!=list(expected[0]) or list(rows)!=[
                    {k:str(v) for k,v in row.items()} for row in expected]:
                raise ValueError('Account choice check failed in '+name)
    print('Verified account choices, terminal alternatives and matching series.')

if __name__ == '__main__':
    verify_amount_choices20()


def test_windows21():
    from pathlib import Path
    from collections import Counter,defaultdict
    import csv
    def load(name):
        f=Path(__file__).resolve().parent/(name+'.csv')
        with f.open(encoding='utf-8-sig',newline='') as s:rows=list(csv.DictReader(s))
        verify(all(None not in x and None not in x.values()for x in rows),name+' fields')
        return rows
    def byrow(name):
        data=load(name); d={r['book_row']:r for r in data}
        verify(len(d)==len(data)==219,name+' rows');return d
    prior=byrow('buyer_review');curr=byrow('window_controls');choices=byrow('selection_controls')
    verify(prior.keys()==curr.keys()==choices.keys(),'workbook rows')
    w=load('year_window');look=defaultdict(dict)
    for t in w:
        verify(t['result'] in ('empty','present') and (t['result']=='empty')==(int(t['contracts'])==0),'year status')
        look[t['project_tag']][t['relative']]=t
    verify(len(w)==552 and len(look)==184,'year records')
    for k,d in look.items():
        verify(len(d)==3 and len({t['role']for t in d.values()})==1 and sum(t['result']=='present'for t in d.values())<=1,'year test')
        y=int(d['given']['fiscal']);verify(int(d['earlier']['fiscal'])==y-1 and int(d['later']['fiscal'])==y+1,'window')
    verify({r['digest'] for r in w if r['role']=='case' and r['result']=='present'}=={r['digest']for r in load('document_checks')if r['document']=='detail'},'four rechecks')
    verify(Counter(r['relative']for r in w if r['role']=='buyer'and r['result']=='present')=={'given':105,'earlier':47,'later':4},'year outcomes')
    verify(Counter(r['state']for r in curr.values())=={'given':79,'adjacent':48,'multi_line':1,'repeated':68,'absent':23},'eligibility')
    for i,p in prior.items():
        t=curr[i];d=look[t['project_tag']];choice=choices[i]
        verify(t['project_tag']==p['project_tag']==choice['project_tag'] and p['digest']==d['given']['digest'],'source tags')
        kept=[r['fiscal']for r in d.values()if r['result']=='present']
        verify(kept==([t['return_fy']]if t['return_fy']else []),'returned year')
        if p['state']=='repeated':verify(t['state']=='repeated','repeated keys')
        elif p['state']=='one':verify(t['state']=='given'and all(t[k]==p[k]for k in ('signing','amount','end_day','number','wording')),'prior keys')
        elif t['state']=='adjacent':verify(t['signing']=='different' and t['contracts']=='1','new comparisons')
    verify(sum(r['state']=='adjacent'and r['amount']=='same' for r in curr.values())==8,'adjacent amounts')
    alts=load('pair_candidates');parts=load('agency_parts')
    verify(len(parts)==12 and sum(int(t['agency_rows'])for t in parts)==15315 and sum(int(t['candidate_lines'])for t in parts)==120,'agency coverage')
    verify({t['digest']for t in parts}=={t['file_digest']for t in load('annual_parts')},'same files')
    verify(len(alts)==124 and len(set(t['candidate']for t in alts))==120 and sum(t['project']=='same'for t in alts)==32,'pair coverage')
    groups=Counter(r['date_amount_group']for r in choices.values())
    for i,t in choices.items():
        rows=[r for r in alts if r['book_row']==i]
        verify(int(t['book_count'])==groups[t['date_amount_group']]and int(t['candidates'])==len(rows),'date group')
        verify(int(t['same_project'])==sum(x['project']=='same'for x in rows)and int(t['joint_support'])==sum(x['number']==x['name']=='same' and x['subject']=='yes' for x in rows),'comparison')
    single=[r for r in choices.values() if r['candidates']=='1']
    verify(len(single)==121 and sum(int(t['same_project']) for t in single)==32,'singleton rows')
    rival=[t['book_row']for t in single if t['same_project']=='0'and t['joint_support']=='1']
    verify(len(rival)==25 and [v['book_row']for v in alts if v['book_row']in rival and v['end_day']=='same']==['63'],'conditional support')
    for i in ['14','61']:
        r,=[v for v in alts if v['book_row']==i]
        verify(r['candidate']=='C41'and r['part']=='1' and r['source_row']=='178337' and r['end_day']=='different','shared candidate')
    print('PASS 552 service windows, 219 workbook rows, 124 date and amount pairings, 25 alternate leads.')
    print('Checks concern the published comparisons. The workbook and underlying service records are needed to verify source extraction.')
test_windows21()


def amount_stocks21(base):
    """Compare reported stocks to feasible draft schedules, in integer satang."""
    import csv
    from functools import lru_cache
    from hashlib import sha256
    from itertools import combinations

    def require(x):
        if not x: raise ValueError('Unexpected aggregate balance or comparison')

    def read(name):
        with (base/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            return list(csv.DictReader(f))

    def signed(r,k):
        n=int(r[k+'_satang'])
        side=r[k+'_side']
        require(n>=0 and ((side=='zero')==(n==0)))
        return n*{'debit':1,'credit':-1,'zero':0}[side]

    bua,phi,ban='61077369414','61067298418','63107292670'
    ref={r['id']:r for r in read('stage_check')}
    weights={r['id']:tuple(int(v[:-1]) for v in r['weights'].split()) for r in read('drafts')}
    delivery={r['id']:r['delivered'][:7] for r in read('progress')}
    prices={k:int(ref[k]['card_satang']) for k in weights}
    for k in (bua,phi,ban):require(sum(weights[k])==100 and prices[k]%100==0)
    reports={(r['unit'],r['period']):r for r in read('office_periods')}
    movements={(r['id'],r['line']):r for r in read('office_choices')}
    require(sha256((base/'office_stocks.csv').read_bytes().replace(b'\r\n',b'\n')).hexdigest()==
            '1b5b9c1bdedf4ed1e2c30df0d26a633be78c7f1048a459925a0de8516949be3c')
    balances={(r['id'],r['period'],r['item']):(signed(r,'opening'),signed(r,'closing'))
              for r in read('office_stocks')}
    keys={'construction':'g1211010101','construction_clearing':'g1211010102',
          'structures':'g1205040101','structures_clearing':'g1205040102'}
    months={}
    for k,unit,count in [(bua,'Khorat',13),(ban,'Udon',12)]:
        dates=sorted({m for uid,m,key in balances if uid==k})
        require(len(dates)==count and dates[-1]==delivery[k])
        months[k]=dates
        for j,m in enumerate(dates,1):
            doc=reports[unit,m]
            require(doc['status']=='present')
            for key in list(keys)[:4 if k==bua else 2]:
                start,stop=balances[k,m,key]
                d,c=(int(movements[k,keys[key]+s]['m%02d_satang'%j]) for s in 'DC')
                require(start+d-c==stop)
                if key=='construction':
                    require((start,stop)==(int(doc['opening_satang']),int(doc['closing_satang'])))

    @lru_cache(None)
    def groups(stages,order):
        # Reserve the final stage until the final positive group.
        out={(sum(stages),())}
        for n in range(len(stages)):
            samples=[stages[:n]] if order=='fixed' else combinations(stages[:-1],n)
            for take in set(samples):
                rest=list(stages)
                for w in take: rest.remove(w)
                out.add((sum(take),tuple(rest)))
        return sorted(out)

    def stocks(k,items):
        return [tuple(sum(balances[k,m,x][side] for x in items) for side in (0,1))
                for m in months[k]]

    joint=stocks(bua,keys)
    require(all(x[1]==y[0] for x,y in zip(joint,joint[1:])))
    require(all(a<=b for a,b in joint))
    increments=[(m,b-a) for m,(a,b) in zip(months[bua],joint) if b>a]
    remaining=prices[bua]+prices[phi]-sum(v for m,v in increments)
    summaries=[]; examples=[]

    def allocations(order):
        # Find all monthly share pairs. For each month either or both projects
        # can take the shortfall, as long as nonempty groups stay positive.
        out=set()
        def step(i,b,p,cb,cp,left,seq):
            if i==len(increments):
                if not b and not p and left==0:out.add(seq)
                return
            m,g= increments[i]
            for x,r in groups(b,order):
                if (not r)!=(m>=delivery[bua]):continue
                for y,t in groups(p,order):
                    if (not t)!=(m>=delivery[phi]):continue
                    u=x*prices[bua]//100; v=y*prices[phi]//100
                    gap=u+v-g
                    if not 0<=gap<=left:continue
                    for s,h in ([(1,0),(0,1),(1,1)] if gap else [(0,0)]):
                        if cb+s>2 or cp+h>1:continue
                        # Inclusive interval for the Bua Yai cut, in satang.
                        lo=max(s,gap-((v-1) if h else 0))
                        hi=min((u-1) if s else 0,gap-h)
                        if lo<=hi:
                            step(i+1,r,t,cb+s,cp+h,left-gap,seq+((x,y,lo,hi,gap),))
        step(0,weights[bua],weights[phi],0,0,remaining,())
        return sorted(out)

    def bounds(row):
        return (prices[bua]-sum(t[3] for t in row),prices[bua]-sum(t[2] for t in row))

    def joint_summary(rule,rows):
        intervals=sorted(map(bounds,rows))
        united=[]
        for a,b in intervals:
            if not united or a>united[-1][1]+1:united.append([a,b])
            else: united[-1][1]=max(b,united[-1][1])
        def hits(field):
            return len({tuple(z[:2] for z in r) for r in rows
                        if bounds(r)[0]<=int(ref[bua][field])<=bounds(r)[1]})
        summaries.append(dict(id=bua,rule=rule,months=13,kept=13 if rows else '',
            schedules=len({tuple(t[:2] for t in row) for row in rows}),
            cases=len(rows),low_satang=united[0][0] if united else '',
            high_satang=united[-1][1] if united else '',
            totals=sum(b-a+1 for a,b in united),dga_total=hits('dga_satang'),
            print_total=hits('printed_satang'),dga_after_first=''))

    def show(vals):return ' '.join(str(x) for x in vals)
    rows=allocations('free')
    joint_summary('joint',rows)
    joint_summary('separate_cuts',[r for r in rows if all(not (z[2] and z[3]<z[4]) for z in r)])
    joint_summary('seven_each',[r for r in rows if all(sum(t[i]>0 for t in r)==7 for i in (0,1))])
    joint_summary('draft_order',allocations('fixed'))
    for j,row in enumerate(rows,1):
        low,high=bounds(row)
        examples.append(dict(id=bua,rule='joint',case=j,periods=show(m for m,v in increments),
            shares_pct=show(z[0] for z in row),other_pct=show(z[1] for z in row),
            cut_floor_satang=show(z[2] for z in row),cut_cap_satang=show(z[3] for z in row),
            combined_cut_satang=show(z[4] for z in row),low_satang=low,high_satang=high,
            after_first_satang=''))

    def align(values,order,limit):
        # Keep the opening and last closing. Omission leaves an unconstrained
        # interval. A flat balance requires no additional stage.
        @lru_cache(None)
        def fit(i,prev,stages,cuts):
            if i==len(values):return {()} if not stages else set()
            last=i==len(values)-1
            out=set()
            if i and not last:
                out.update(('x',)+tail for tail in fit(i+1,prev,stages,cuts))
            growth=values[i]-prev
            for x,rest in groups(stages,order):
                if (not rest)!=last or growth<0 or bool(growth)!=bool(x):continue
                cut=x*prices[ban]//100-growth
                if cut<0 or (cut and cuts==limit):continue
                for tail in fit(i+1,values[i],rest,cuts+int(cut>0)):
                    out.add((x,)+tail)
            if not out:return set()
            minimum=min(row.count('x') for row in out)
            return {row for row in out if row.count('x')==minimum}
        return sorted(fit(0,0,weights[ban],0),key=show)

    for limit in (2,3):
        for order in ('free','fixed'):
            for label,items in [('work',['construction']),('with_clearing',['construction','construction_clearing'])]:
                name=label+'_'+order+'_'+str(limit)
                series=stocks(ban,items)
                values=[series[0][0]]+[z[1] for z in series]
                solutions=align(values,order,limit)
                require(solutions)
                hits=0
                for j,row in enumerate(solutions,1):
                    prev=0; cuts=[]
                    for pct,g in zip(row,values):
                        if pct=='x':continue
                        cuts.append(pct*prices[ban]//100-(g-prev))
                        prev=g
                    after=prices[ban]-next((n for n in cuts if n),0)
                    hits+=int(after==int(ref[ban]['dga_satang']))
                    examples.append(dict(id=ban,rule=name,case=j,periods='opening '+show(months[ban]),
                        shares_pct=show(row),other_pct='',cut_floor_satang='',cut_cap_satang='',
                        combined_cut_satang='',low_satang=prev,high_satang=prev,after_first_satang=after))
                summaries.append(dict(id=ban,rule=name,months=len(months[ban]),
                    kept=len(months[ban])-solutions[0].count('x'),schedules=len(solutions),cases=len(solutions),
                    low_satang=values[-1],high_satang=values[-1],totals=1,
                    dga_total=len(solutions) if values[-1]==int(ref[ban]['dga_satang']) else 0,
                    print_total=len(solutions) if values[-1]==int(ref[ban]['printed_satang']) else 0,
                    dga_after_first=hits))
    # Preserve each time series as one labelled observation per schedule and period.
    expanded=[]
    for trial in examples:
        values={k:trial[k].split() for k in ('periods','shares_pct','other_pct','cut_floor_satang','cut_cap_satang','combined_cut_satang')}
        count=len(values['periods'])
        require(all(len(v) in (0,count) for v in values.values()))
        for slot in range(count):
            row={k:(values[k][slot] if values[k] else '') if k in values else v for k,v in trial.items()}
            expanded.append(dict(id=row.pop('id'),case=row.pop('case'),sequence=slot+1,**row))
    return {'amount_stocks':summaries,'stock_paths':expanded}


def verify_amount_stocks21():
    import csv
    from pathlib import Path
    base=Path(__file__).resolve().parent
    for name,expected in amount_stocks21(base).items():
        with (base/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f)
            if reader.fieldnames!=list(expected[0]) or list(reader)!=[
                    {k:str(v) for k,v in row.items()} for row in expected]:
                raise ValueError('Stock comparison mismatch in '+name)
    print('Verified monthly balances, joint project ranges and closing comparisons.')

if __name__=='__main__':
    verify_amount_stocks21()

def comparison22(inputs,bench,checks,models):
    """Exact fixed-margin accounting and item-price feasibility. No random sampling."""
    from collections import defaultdict,Counter
    from fractions import Fraction
    def need(x):
        if not x:raise ValueError('Comparison invariant')
    by={t['id']:t for t in inputs}
    need(len(by)==len(inputs)==695 and set(by)=={t['id'] for t in bench})
    rows=[]
    for r in bench:
        a=by[r['id']]
        need(a['fy']==r['fy']and a['method']==r['method'] and int(a['budget_satang'])>0)
        if int(r['listed'])<2:continue
        rows.append(dict(r,unit=a['unit_tag'],kind=a['project_kind'],budget=int(a['budget_satang'])))
    def assess(pool,scope,rule,base=1000000):
        g=defaultdict(list)
        for r in pool:
            info=[r[key] for key in ['method','unit','kind','listed','fy']]
            dims={'pooled':0,'procedure':1,'buyer_type':3,'entries':4,'year':5,'band':5,'exact':5}[rule]
            key=info[:dims]
            if rule=='band':key.append((r['budget']//(100*base)).bit_length())
            if rule=='exact':key.append(r['budget'])
            g[tuple(key)].append(r)
        c=Counter();expect=Fraction()
        for v in g.values():
            n=len(v);a,b,observed=[sum(t[k]=='True' for t in v)for k in ('pge','peer','pair')]
            lo=max(0,a+b-n);hi=min(a,b);free=hi>lo
            need(lo<=observed<=hi)
            c.update(eligible=n,pge_lists=a,peer_lists=b,joint=observed,low=lo,high=hi,variable_rows=n*int(free),variable_groups=int(free),variable_joint=observed*int(free))
            expect+=Fraction(a*b,n)
        return dict(scope=scope,group_rule=rule,base_thb=base if rule=='band' else '',cells=len(g),**c,reference_1e4=int(expect*10000+Fraction(1,2)))
    main=[];stress=[]
    for s in ['all','SEL','EB']:
        pool=[r for r in rows if s=='all'or r['method']==s]
        for level in ['pooled','procedure','buyer_type','entries','year','band','exact']:main.append(assess(pool,s,level))
        for k in range(16):stress.append(assess(pool,s,'band',1000000+k*62500))
    need(main[0]['eligible']==631 and main[0]['joint']==45 and main[6]['variable_rows']==0)
    quote=defaultdict(Counter)
    need(len(models)==12)
    for r in models:
        q=r['quote'];k=r['item'];qty=int(r['boxes'])
        need(qty==(700 if k=='black'else 650))
        quote[q]['digits']+=int(r['digit_satang']);quote[q]['words']+=int(r['word_satang'])
    need(len(quote)==3 and all(min(q[k]for q in quote.values())==1574625000 for k in ('digits','words')))
    need(sum(t['digit_satang']!=t['word_satang']for t in models)==1)
    black,blue=[int(r['digit_satang'])//int(r['boxes']) for r in models[:2]]
    need((black,blue)==(429000,653500))
    report,=[r for r in checks if r['id']=='66037298094']
    out=[]
    for key,field in [('award','award_satang'),('visible_offer','minimum_visible_satang')]:
        target=int(report[field]);gap=quote['A']['digits']-target
        for step in (100,1):
            need(gap>0 and gap%(50*step)==0)
            rem=gap//(50*step)
            sol=[(x,(rem-14*x)//13) for x in range(rem//14+1)if (rem-14*x)%13==0]
            need(all(x*step<black and y*step<blue for x,y in sol))
            for equal in (True,False):
                count=sum(int(y%3==0) if equal else (y+1)*(y+2)//2 for x,y in sol)
                out.append(dict(record_kind=key,target_satang=target,gap_satang=gap,step_satang=step,colours='equal'if equal else 'independent',solutions=count))
    return {'overlap_checks':main,'overlap_stress':stress,'price_models':out}


def verify_extension22():
    from pathlib import Path
    import csv
    from collections import Counter
    def load(n):
        with (Path(__file__).parent/(n+'.csv')).open(encoding='utf-8-sig',newline='')as f:
            rows=list(csv.DictReader(f))
        verify(all(None not in x and None not in x.values() for x in rows),n+' width')
        return rows
    b=load('benchmark');src=load('search_refresh');case=load('case_refresh')
    verify(len(src)==20 and sum(int(t['compared'])for t in src)==696 and all(t['current_count']==t['previous_count']==t['compared']for t in src),'search refresh')
    yrs=Counter((t['method'],fy)for t in b for fy in t['fy'].split('|'))
    verify(all(yrs[t['method'],t['fy']]==int(t['compared'])for t in src),'fiscal counts')
    verify(len(case)==27 and len({(t['id'],t['record_kind'])for t in case})==27 and all(t['current_digest']==t['previous_digest'] for t in case),'case checks')
    check=load('report_check');inputs=load('overlap_inputs');q=load('survey_lines')
    verify(len([t for t in b if int(t['listed'])==1])==64 and all(t['pge']==t['peer']=='False'for t in b if int(t['listed'])==1),'singletons')
    common={t['id']for t in b if t['pair']=='True'}
    verify(len(common)==45 and {r['unit_tag']for r in inputs if r['id']in common}=={'U1'},'unit concentration')
    verify(Counter((r['method'],r['project_kind'])for r in inputs if r['id']in common)=={('SEL','service'):41,('EB','goods'):1,('EB','service'):3},'project types')
    verify(len(set(t['unit_tag']for t in inputs))==76,'unit coverage')
    verify([r['item']for r in q]==['black','cyan','pink','yellow']*3,'items')
    verify([(r['quote'],r['item'])for r in q if int(r['printed_copies'])>1]==[('B','pink')],'duplicate amount')
    verify([(r['quote'],r['item'],int(r['word_satang'])-int(r['digit_satang']))for r in q if r['digit_satang']!=r['word_satang']]==[('B','yellow',32675000)],'one line with different readings')
    v=comparison22(inputs,b,check,q)
    for k,expected in v.items():
        verify(load(k)==[{a:str(n)for a,n in r.items()}for r in expected],k+' arithmetic')
    verify([r['solutions']for r in v['price_models']]==[1,139,64,230307424,0,321,55,146075380],'four-product constraints')
    print('PASS 20 annual search cells, 27 public record checks, 21 overlap specifications, 48 budget variants and 8 price models.')
    print('The reference is a conditional mean under uniform permutation, not a test of conduct. Scans need separate verification.')
verify_extension22()


def amount_timing22(base):
    """Can earlier capital-budget credits be matched to retained office balances?"""
    import csv
    from collections import defaultdict
    from itertools import accumulate, combinations, product
    from functools import lru_cache
    def require(test):
        if not test:raise ValueError('Unexpected timing input')
    def read(name):
        with (base/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            return list(csv.DictReader(f))
    B,P,U='61077369414','61067298418','63107292670'
    ref={r['id']:r for r in read('stage_check')}
    price={k:int(ref[k]['card_satang']) for k in (B,P,U)}
    weights={r['id']:tuple(int(v[:-1]) for v in r['weights'].split()) for r in read('drafts')}
    paths=defaultdict(list)
    rules=('joint','with_clearing_free_2','work_free_2')
    for row in read('stock_paths'):
        if row['rule'] in rules:paths[row['rule'],int(row['case'])].append(row)
    require([sum(r==name for r,n in paths) for name in rules]==[37,3,3])
    def val(r,field):
        return int(r[field+'_satang'])*{'debit':1,'credit':-1,'zero':0}[r[field+'_side']]
    stocks={(r['id'],r['period'],r['item']):(val(r,'opening'),val(r,'closing')) for r in read('office_stocks')}
    movements=read('office_choices')
    def union(intervals):
        out=[]
        for a,b in sorted(intervals):
            if b<a:continue
            if out and a<=out[-1][1]+1:out[-1]=(out[-1][0],max(out[-1][1],b))
            else:out.append((a,b))
        return out
    # Every cumulative stock is a + d*x. Only one joint case has a free
    # integer x, the extra Bua Yai cut above its December minimum.
    def restrict(lo,hi,a,d,left,right):
        if d==1:return max(lo,left-a),min(hi,right-a)
        if d==-1:return max(lo,a-right),min(hi,a-left)
        require(d==0)
        return (lo,hi) if left<=a<=right else (1,0)
    @lru_cache(None)
    def take(stages,pct):
        out=set()
        if pct==sum(stages):return [(stages,())]
        for n in range(1,len(stages)):
            for block in combinations(stages[:-1],n):
                if sum(block)!=pct:continue
                rest=list(stages)
                for w in block:rest.remove(w)
                out.add((block,tuple(rest)))
        return sorted(out)
    def match(groups,credits,lag,unit,width,project):
        # Each group is (first possible month, last possible month, weight,
        # cumulative constant, slope). Older groups clear first.
        top=price[project]
        lo,hi=0,width
        for i,c in enumerate(credits,1):
            due=[g for g in groups if g[1]+lag<=i]
            available=[g for g in groups if g[0]<=i]
            a,d=due[-1][-2:] if due else (0,0)
            lo,hi=restrict(lo,hi,a,d,0,c)
            a,d=available[-1][-2:] if available else (0,0)
            lo,hi=restrict(lo,hi,a,d,c,top)
            if lo>hi:return []
        if unit=='satang':return [(lo,hi)]
        # Partition x where a credit boundary equals a group boundary.
        points={lo,hi+1}
        for _,_,_,a,d in groups:
            if d:
                for c in credits:
                    if lo<=c-a<=hi:points.update((c-a,c-a+1))
        out=[]
        for u,v in zip(sorted(points),sorted(points)[1:]):
            pieces=[];a=d=0
            for _,_,pct,b,e in groups:
                mid=sorted({(c,0) for c in credits if a+d*u<c<b+e*u})
                edges=[(a,d)]+mid+[(b,e)]
                pieces.append((pct,tuple((t-s,j-h) for (s,h),(t,j) in zip(edges,edges[1:]))))
                a,d=b,e
            if unit=='group':
                if all(len(q)==1 for p,q in pieces):out.append((u,v-1))
                continue
            # Split each nominal group into complete draft stages. At least
            # one satang remains per stage. A reduced group can divide its
            # reduction across stages. The final stage stays in the last part.
            def assign(j,remaining,x,y):
                if j==len(pieces):
                    if not remaining:out.append((x,y))
                    return
                pct,parts=pieces[j]
                for block,rest in take(remaining,pct):
                    def divide(z,items,l,h):
                        if z==len(parts):
                            if not items:assign(j+1,rest,l,h)
                            return
                        a,d=parts[z]
                        if z==len(parts)-1:options=[items]
                        else:
                            pool=items if rest else items[:-1]
                            options=set(sub for n in range(1,len(items)) for sub in combinations(pool,n))
                        for sub in options:
                            if not sub:continue
                            m,n=restrict(l,h,a,d,len(sub),sum(sub)*top//100)
                            if m>n:continue
                            left=list(items)
                            for w in sub:left.remove(w)
                            divide(z+1,tuple(left),m,n)
                    divide(0,block,x,y)
            assign(0,weights[project],u,v-1)
        return union(out)

    summary=[]; details=[]
    for rule in rules:
        k,project=(B,P) if rule=='joint' else (U,U)
        dates=sorted({m for i,m,_ in stocks if i==k})
        require(dates[0].endswith('-10') and dates[10].endswith('-08'))
        row,=[r for r in movements if r['id']==k and r['line']=='g4307010104C']
        require(row['start']==dates[0])
        raw=[int(row['m%02d_satang'%i]) for i in range(1,12)]
        require(min(raw)>=0 and sum(x>0 for x in raw)==6)
        def gross(c):
            if k==B:return c
            choices=[v for v in range(max(0,10*c//9-1),10*c//9+3) if (9*v+5)//10==c]
            require(len(choices)==1)
            return choices[0]
        opening=stocks[k,dates[0],'construction'][0] if k==U else 0
        credits=[opening+c for c in accumulate(map(gross,raw))]
        options=[]
        for (label,num),rows in paths.items():
            if label!=rule:continue
            groups=[];width=0;prior=0
            if k==B:
                a=0
                for row in rows:
                    m=dates.index(row['periods'])+1
                    pct=int(row['other_pct'])
                    a+=price[P]*pct//100-int(row['combined_cut_satang'])+int(row['cut_floor_satang'])
                    gap=int(row['cut_cap_satang'])-int(row['cut_floor_satang'])
                    require(not (width and gap))
                    width+=gap
                    if pct:groups.append((m,m,pct,a,int(width>0)))
                level=int(rows[0]['high_satang'])
                require(level-width==int(rows[0]['low_satang']))
            else:
                groups.append((0,0,int(rows[0]['shares_pct']),opening,0))
                for j,row in enumerate(rows[1:],1):
                    if row['shares_pct']=='x':continue
                    m=row['periods']
                    a=stocks[U,m,'construction'][1]
                    if rule.startswith('with_'):a+=stocks[U,m,'construction_clearing'][1]
                    p=int(row['shares_pct'])
                    if p:groups.append((prior+1,j,p,a,0))
                    prior=j
                level=price[U]-price[U]*groups[0][2]//100+opening
                require(level==int(rows[0]['after_first_satang']))
            require(sum(g[2] for g in groups)==100)
            options.append((num,groups,width,level))
        for cutoff in ([4,11] if k==B else [9,11]):
            for lag,unit in product((0,1,2),('satang','stage','group')):
                row=dict(id=k,rule=rule,through=dates[cutoff-1],lag=lag,unit=unit)
                ranges=[]
                for num,groups,width,level in options:
                    for lo,hi in match(groups,credits[:cutoff],lag,unit,width,project):
                        a,b=level-hi,level-lo
                        ranges.append((a,b))
                        details.append(dict(**row,case=num,low_satang=a,high_satang=b))
                vals=union(ranges)
                def reaches(field):
                    return int(any(a<=int(ref[k][field])<=b for a,b in vals))
                summary.append(dict(**row,measure='total' if k==B else 'after_first',
                    cases=len({r['case'] for r in details if all(r[f]==v for f,v in row.items())}),
                    values=sum(b-a+1 for a,b in vals),low_satang=vals[0][0] if vals else '',
                    high_satang=vals[-1][1] if vals else '',dga=reaches('dga_satang'),
                    printed=reaches('printed_satang') if k==B else ''))
    return {'amount_timing':summary,'timing_checks':details}


def verify_amount_timing22():
    import csv
    from pathlib import Path
    base=Path(__file__).resolve().parent
    for name,expected in amount_timing22(base).items():
        with (base/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f)
            if reader.fieldnames!=list(expected[0]) or list(reader)!=[
                    {k:str(v) for k,v in row.items()} for row in expected]:
                raise ValueError('Timing comparison mismatch in '+name)
    print('Verified capital-budget credit timing against stock cases.')

if __name__=='__main__':
    verify_amount_timing22()

def gaps23(base):
    """Conditional ledger assignments, masked offer controls and a public manual."""
    import csv
    from collections import Counter, defaultdict
    from functools import lru_cache
    from itertools import accumulate, combinations, product, chain
    from pathlib import Path

    def require(ok):
        if not ok:
            raise ValueError('Unexpected input in office or filing comparison')
    def read(name):
        with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig', newline='') as src:
            return list(csv.DictReader(src))
    def keyed(name):
        records=read(name)
        out={r['id']:r for r in records}
        require(len(out)==len(records))
        return out
    def signed(r,k):
        return int(r[k+'_satang'])*{'debit':1,'credit':-1,'zero':0}[r[k+'_side']]
    def show(xs):
        return ' '.join(map(str,xs))

    B,P,U,S,T='61077369414','61067298418','63107292670','62087576777','66037298094'
    ref=keyed('stage_check')
    drafts=keyed('drafts')
    W={i:tuple(int(v[:-1]) for v in drafts[i]['weights'].split()) for i in (B,P,U)}
    A={i:int(ref[i]['card_satang']) for i in W}
    require(all(sum(W[i])==100 and A[i]%100==0 for i in W))
    stock={(r['id'],r['period'],r['item']):(signed(r,'opening'),signed(r,'closing'))
           for r in read('office_stocks')}
    credit={r['id']:r for r in read('office_choices') if r['line']=='g4307010104C'}
    def periods(i):
        dates=sorted({m for k,m,x in stock if k==i})
        require(dates[0]==credit[i]['start'])
        return dates
    def flow(i,n):
        return [int(credit[i]['m%02d_satang'%j]) for j in range(1,n+1)]

    # A constructive family. The total joint change less all 12 credits is the
    # lower bound for Bua Yai if Phimai closes by September. Any credit outside
    # Phimai raises that bound one-for-one. Cap at the prior joint maximum.
    dates=periods(B)
    require(len(dates)==13 and dates[2:4]==['2018-12','2019-01'])
    items=('construction','construction_clearing','structures','structures_clearing')
    pair=[tuple(sum(stock[B,m,k][s] for k in items) for s in (0,1)) for m in dates]
    require(all(x[1]==y[0] for x,y in zip(pair,pair[1:])))
    rise=[b-a for a,b in pair]
    raw=flow(B,12)
    lo=sum(rise)-sum(raw)
    paths=defaultdict(dict)
    for r in read('stock_paths'):
        if r['rule']=='joint':paths[int(r['case'])][r['periods']]=r
    require(len(paths)==37)
    hi=max(A[B]-sum(int(r['cut_floor_satang']) for r in p.values()) for p in paths.values())
    cap=hi-lo
    dga=int(ref[B]['dga_satang'])-lo
    require(0<dga<cap<raw[3] and lo==int(ref[B]['printed_satang']))
    # Whole-stage witness. The final draft stage is the final listed entry.
    b=[(),(),(10,),(8,),(8,),(8,),(),(),(),(8,8),(8,12),(),(18,12)]
    p=[(),(),(10,10),(),(10,),(),(10,),(),(12,),(8,15),(15,10),(),()]
    # Which recognition month supplies each credited stage, zero-based.
    paid=[(),(),(),((2,10),(2,10)),((4,10),),(),((6,10),),(),((8,12),),
          ((9,8),),((9,15),),((10,15),(10,10))]
    for label,blocks in ((B,b),(P,p)):
        seq=list(chain.from_iterable(blocks))
        require(Counter(seq)==Counter(W[label]) and seq[-1]==W[label][-1])
    require(list(chain.from_iterable(paid))==[(j,w) for j,block in enumerate(p) for w in block])
    require(all(0<=j-h<=1 for j,g in enumerate(paid) for h,w in g))
    def amount(i,stages,cut):
        require(0<=cut and (cut==0 or cut<stages[0]*A[i]//100))
        return sum(stages)*A[i]//100-cut
    phi_cut=A[P]-sum(raw)
    require(sum(rise)==A[B]+A[P]-phi_cut-cap-(A[B]-hi))
    shares=[]
    for j,m in enumerate(dates):
        if rise[j]:
            r=paths[28][m]
            require((int(r['shares_pct']),int(r['other_pct']))==(sum(b[j]),sum(p[j])))
        for x in (0,dga,cap):
            # Each equality is affine in x. The endpoints prove all integer
            # values in between, including per-stage positivity.
            pb=amount(B,b[j],cap-x if j==2 else A[B]-hi if j==12 else 0)
            pp=amount(P,p[j],phi_cut+x if j==2 else 0)
            require(pb+pp==rise[j])
            if j<12:
                credited=amount(P,tuple(w for _,w in paid[j]),phi_cut+x if j==3 else 0)
                require(credited+(x if j==3 else 0)==raw[j])
        shares.append(dict(id=B,period=m,joint_rise_satang=rise[j],bua_stages_pct=show(b[j]),
            phimai_stages_pct=show(p[j]),bua_base_satang=amount(B,b[j],cap if j==2 else A[B]-hi if j==12 else 0),
            phimai_base_satang=amount(P,p[j],phi_cut if j==2 else 0),
            credit_satang=raw[j] if j<12 else '',
            credit_stages_pct=show(w for h,w in paid[j]) if j<12 else '',
            credit_from=show(dates[h] for h,w in paid[j]) if j<12 else '',
            outside_cap_satang=cap if j==3 else 0 if j<12 else '',
            outside_dga_satang=dga if j==3 else 0 if j<12 else ''))

    # For each Udon boundary use a single report and either one or both
    # accounts. Equal observations are a single choice regardless of source.
    dates=periods(U)
    require(len(dates)==12 and dates[-1]=='2022-09' and drafts[U]['retention_pct']=='10')
    def levels(m,s):
        w=stock[U,m,'construction'][s]
        return w+stock[U,m,'construction_clearing'][s],w
    opening,work=levels(dates[0],0)
    require(opening==work)
    # A = close with clearing, B = construction close, C = next opening
    # with clearing, D = next construction opening.
    options=[dict(zip('ABCD',levels(m,1)+(levels(dates[j+1],0) if j<11 else ())))
             for j,m in enumerate(dates)]
    @lru_cache(None)
    def bundles(weights):
        # Preserve the last draft position even if another stage has its weight.
        out=set()
        for n in range(1,len(weights)):
            for block in combinations(weights[:-1],n):
                remaining=list(weights[:-1])
                for w in block:remaining.remove(w)
                out.add((sum(block),tuple(remaining)+weights[-1:]))
        if weights:out.add((sum(weights),()))
        return sorted(out)
    @lru_cache(None)
    def fit(j,h,weights,cuts):
        if j==13:return {((),())} if not weights else set()
        out=set()
        values={opening} if j==0 else set(options[j-1].values())
        for y in values:
            if y<h or (j==12 and y==h):continue
            for pct,rest in (bundles(weights) if y>h else [(0,weights)]):
                if bool(rest)!=(j<12):continue
                cut=A[U]*pct//100-y+h
                if cut<0 or (cut and not cuts):continue
                for v,q in fit(j+1,y,rest,cuts-int(cut>0)):
                    out.add(((y,)+v,(pct,)+q))
        return out
    def gross(net):
        values=[x for x in range(max(0,10*net//9-1),10*net//9+3) if (9*x+5)//10==net]
        require(len(values)==1)
        return values[0]
    paid_gross=tuple(accumulate(map(gross,flow(U,11)),initial=opening))
    boundary=[]
    for n,(v,q) in enumerate(sorted(fit(0,0,W[U],2)),1):
        sources=[''.join(k for k,y in choices.items() if x==y)
                 for x,choices in zip(v[1:],options)]
        cuts=[w*A[U]//100-y+x for w,x,y in zip(q,(0,)+v,v)]
        require(sum(x>0 for x in cuts)<=2 and cuts[0]>0)
        after=A[U]-cuts[0]
        def possible(lag):
            return all(v[max(0,j-lag)]<=x<=v[j] for j,x in enumerate(paid_gross))
        group=set(paid_gross)<=set(v)
        boundary.append(dict(id=U,case=n,sources=show(sources),balances_satang="|".join(map(str,v)),
            shares_pct="|".join(map(str,q)),after_first_satang=after,dga_first=int(after==int(ref[U]['dga_satang'])),
            changed_closings=sum('A' not in z for z in sources),
            split_0=int(possible(0)),split_1=int(possible(1)),split_2=int(possible(2)),
            whole_0=int(possible(0) and group),whole_1=int(possible(1) and group),
            whole_2=int(possible(2) and group)))
    tests=[]
    for allowed in ('A','B','AB','AC','BD','ABCD'):
        valid=[r for r in boundary if all(set(z)&set(allowed) for z in r['sources'].split())]
        tests.append(dict(id=U,allowed=allowed,balance_vectors=len({r['balances_satang'] for r in valid}),
            paths=len(valid),dga_first=sum(r['dga_first'] for r in valid),
            min_changed=min((r['changed_closings'] for r in valid),default=''),
            split_1=sum(r['split_1'] for r in valid),whole_1=sum(r['whole_1'] for r in valid),
            dga_whole_1=sum(r['dga_first']*r['whole_1'] for r in valid)))

    # Public masked comparisons. Condition on known row counts and prices.
    pos=keyed('position_checks')
    money=keyed('hidden_prices')
    grain=keyed('overlap_inputs')
    order=keyed('row_order')
    report=keyed('report_check')
    require(len(money)==265)
    pool=[i for i,r in money.items() if r['method']=='EB' and int(r['n'])>=2
          and int(r['agreed_satang'])<int(r['remaining_min_satang'])]
    controls=[]
    def compare(target,criterion,subset):
        same=lambda i:money[i]['agreed_satang']==money[i]['marked_offer_satang']
        eligible=[i for i in subset if money[i]['n']==money[i]['passed']]
        controls.append(dict(id=target,filter=criterion,all_counts=len(subset),
            all_differ=sum(not same(i) for i in subset),all_pass=len(eligible),
            equal=sum(same(i) for i in eligible),differ=sum(not same(i) for i in eligible),
            singleton=eligible[0] if len(eligible)==1 else ''))
    compare('','pooled',pool)
    for kind in ('works','goods','service','rent'):
        compare('',kind,[i for i in pool if grain[i]['project_kind']==kind])
    require(set(grain[i]['project_kind'] for i in pool)=={'works','goods','service','rent'})
    for i in (S,T):
        n=pos[i]['listed']
        require(pos[i]['scope']=='unlinked' and n==pos[i]['passed'] and
                order[i]['filing_blank_slot']=='1' and int(order[i]['visible'])+1==int(n)
                and int(report[i]['award_satang'])<int(report[i]['minimum_visible_satang']))
        scope=[k for k in pool if money[k]['n']==n]
        compare(i,'count',scope)
        scope=[k for k in scope if pos[k]['marked_slot']=='1']
        compare(i,'count_first',scope)
        for field,label in [('project_kind','kind'),('unit_tag','unit'),('fy','year')]:
            scope=[k for k in scope if grain[k][field]==grain[i][field]]
            compare(i,'count_first_'+label,scope)
    source='https://infocenter.oic.go.th/cgd_mdh/topic-detail.php?conid=5786766'
    manual=[dict(revision='2023-04-10',scope='goods',reading=role,pdf_pages=pages,
        printed_pages=printed,source=source,
        sha256='e213515e065c29dd611c7a6aa8a8e2ca0e9a7abd72388632319da884b1aa1234')
        for role,pages,printed in [('filing_documents','94-96','91-93'),('distinct_price_fields','110','107')]]
    return {'credit_share':shares,'boundary_tests':tests,'boundary_paths':boundary,
            'filing_controls':controls,'goods_manual':manual}


def verify_gaps(base):
    import csv
    from pathlib import Path
    counts={}
    for name,expected in gaps23(base).items():
        with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f)
            if reader.fieldnames!=list(expected[0]) or list(reader)!=[
                    {k:str(v) for k,v in row.items()} for row in expected]:
                raise ValueError('Office or filing comparison mismatch in '+name)
        counts[name]=len(expected)
    return counts


if __name__=='__main__':
    from pathlib import Path
    print(verify_gaps(Path(__file__).resolve().parent))

def time_panels23(folder):
    import csv
    from itertools import product
    from fractions import Fraction
    from collections import defaultdict
    from datetime import date
    def rows(stem):
        with (folder/(stem+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
    def check(value):
        if not value: raise ValueError('Date or eligibility check failed')
    events=rows('service_contracts')
    bench={r['id']:r for r in rows('benchmark')}
    inputs={r['id']:r for r in rows('overlap_inputs')}
    check(len(events)==713 and set(bench)==set(inputs)=={r['id'] for r in events})
    cuts=['2025-04-01','2026-05-05','2026-10-01','2026-12-14']
    for e in events:
        date.fromisoformat(e['signed'])
        if e['finish']:date.fromisoformat(e['finish'])
    start={k:min(t['signed'] for t in events if t['id']==k) for k in bench}
    windows=[]
    for i,c in enumerate(cuts):
        for m in ('ALL','EB','SEL'):
            for tag,arr,k in [('sign',events,'signed'),('submission',rows('registers'),'submission_date'),('spanning',events,'signed')]:
                if tag=='spanning':
                    cohort=[a for a in arr if a['signed']<c<=a['finish']]
                else:
                    cohort=[a for a in arr if c<=a[k]<(cuts[i+1] if i+1<len(cuts) else '2026-12-29')]
                group=[a for a in cohort if m=='ALL' or bench[a['id']]['method']==m]
                ids={a['id'] for a in group}
                windows.append(dict(event=tag,method=m,window=c,rows_count=len(group),projects=len(ids),joint_projects=sum(bench[j]['pair']=='True' for j in ids)))
    # The two exclusion screens differ. A state represents the applicable
    # screen for each relevant channel. Joint examples use common exclusions.
    routes=[]
    for i,(m,g,inv,draft) in enumerate(product(('EB','SEL','SPEC'),('inside','excluded','unknown'),('earlier','later','unknown'),('earlier','none_earlier','unknown')),1):
        def route(doc):
            if doc==714 and m=='EB' or doc==715 and m=='SPEC':return 'other'
            if g=='excluded':return 'excluded'
            if g=='unknown':return 'review'
            if inv=='earlier' or doc==715 and draft=='earlier':return 'previous'
            if inv=='unknown' or doc==715 and draft=='unknown':return 'review'
            return 'current'
        routes.append(dict(scenario=i,procedure=m,scope_check=g,invitation=inv,draft_notice=draft,route=route(714),appeal=route(715)))
    groups=[]
    for period,c in [('all','2026-10-01'),('before_expansion','2026-05-05'),('before_pilot','2025-04-01')]:
        for m in ('ALL','EB','SEL'):
            chosen=[k for k,t in bench.items() if start[k]<c and (m=='ALL' or m==t['method'])]
            cells=defaultdict(list)
            for k in chosen:
                t=bench[k];z=inputs[k]
                if int(t['listed'])<2:continue
                base=int(z['budget_satang'])//100000000
                band=0
                while base:
                    band+=1;base//=2
                cells[t['method'],z['unit_tag'],z['project_kind'],t['listed'],t['fy'],band].append(t)
            mean=Fraction();a=b=lo=hi=free=over=eligible=0
            for l in cells.values():
                n=len(l);x,y,z=[sum(t[key]=='True' for t in l)for key in ('pge','peer','pair')]
                a+=x;b+=y;eligible+=n;over+=z;mean+=Fraction(x*y,n)
                lower=max(0,x+y-n);upper=min(x,y)
                check(lower<=z<=upper)
                lo+=lower;hi+=upper;free+=n*(upper>lower)
            groups.append(dict(period=period,method=m,projects=len(chosen),eligible=eligible,first_lists=a,second_lists=b,joint=over,cells=len(cells),low=lo,high=hi,free=free,reference_1e4=int(mean*10000+Fraction(1,2))))
    check(groups[0]['joint']==45 and groups[0]['reference_1e4']==390417)
    return {'calendar_windows':windows,'event_routes':routes,'comparison_sets':groups}

def verify_policy23(folder):
    import csv
    from datetime import date
    def read(n):
        with (folder/(n+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
    for k,v in time_panels23(folder).items():
        if read(k)!=[{a:str(b) for a,b in r.items()} for r in v]:raise ValueError(k)
    laws=read('instruments');items=read('excise_notices')
    if len(laws)!=12 or len(items)!=13:raise ValueError('document index')
    for r in laws+items:
        if len(r['sha256'])!=64 or not r['url'].startswith('https://'):raise ValueError('source fields')
    if {r['doc']:r['effective'] for r in laws if r['effective']}!={'299':'2026-05-05','714':'2026-10-01','715':'2026-10-01','753':'2026-10-01','1005':'2026-12-14'}:raise ValueError('explicit dates')
    t=[r for r in items if r['kind']=='terms']
    if len(t)!=4 or not all(r['minimum_days']=='120' and date.fromisoformat(r['document_day'])<date.fromisoformat(r['bid_due'])for r in t):raise ValueError('terms')
    print('PASS 12 instruments, 13 Excise documents, 36 calendar rows, 81 scenarios and 9 comparison sets. Review scans separately.')
if __name__=='__main__':
    from pathlib import Path
    verify_policy23(Path(__file__).resolve().parent)

def amount_rows24(base):
    """Monthly office line comparisons and the split before the October opening."""
    import csv
    from collections import defaultdict
    from functools import lru_cache
    from itertools import combinations
    from pathlib import Path

    def check(value):
        if not value:
            raise ValueError("Inconsistent inputs for office amount comparisons")
    def read(name):
        with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='') as stream:
            return list(csv.DictReader(stream))
    def show(values):
        return '|'.join(map(str,values))
    def count_amounts(ranges):
        n=end=0
        for lo,hi in sorted(ranges):
            check(0<lo<=hi)
            n+=max(0,hi-max(end,lo-1))
            end=max(end,hi)
        return n
    B,P,U='61077369414','61067298418','63107292670'
    ref={r['id']:r for r in read('stage_check')}
    unit={i:int(ref[i]['card_satang'])//100 for i in [B,P,U]}
    check(all(100*unit[i]==int(ref[i]['card_satang']) for i in unit))
    dates=[r['period'] for r in read('credit_share')]
    rises=[int(r['joint_rise_satang']) for r in read('credit_share')]
    check(len(dates)==13 and dates[2]=='2018-12' and dates[-1]=='2019-10')
    # All variable amounts in the 37 cases occur in December. Use Bua Yai
    # coordinates for both branches. For Phimai subtract its line from the rise.
    paths=defaultdict(dict)
    for r in read('stock_paths'):
        if r['rule']!='joint':
            continue
        j=dates.index(r['periods'])
        a=unit[B]*int(r['shares_pct'])
        check(a+unit[P]*int(r['other_pct'])-int(r['combined_cut_satang'])==rises[j])
        lo=a-int(r['cut_cap_satang'])
        hi=a-int(r['cut_floor_satang'])
        check(0<=lo<=hi<=rises[j] and (lo==hi or j==2))
        paths[int(r['case'])][j]=(lo,hi)
    check(len(paths)==37)
    cases={k:[p.get(j,(0,0)) for j in range(13)] for k,p in paths.items()}
    check(all(all(j in p or not rises[j] for j in range(13)) for p in paths.values()))
    lines=sorted((r for r in read('office_choices') if r['id']==B),key=lambda r:r['line'])
    cols={k:tuple(int(r[c]) if r[c] else None for c in ('m%02d_satang'%j for j in range(1,14)))
          for k,r in enumerate(lines,1)}
    check(len(cols)==len({r['line'] for r in lines}) and all(r['start']==dates[0] for r in lines))
    credits=[sorted((v[j],k) for k,v in cols.items() if lines[k-1]['line'].endswith('C')
                    and v[j] and v[j]>0) for j in range(12)]
    tests=[]
    matches=[]
    def compare(branch,target='free',adjust=False,n=12,omit=None):
        cap=int(ref[B][target+'_satang']) if target!='free' else None
        use={k:v[:n] for k,v in cols.items() if None not in v[:n]}
        best=None
        winners=[]
        trials=eligible=0
        repeats=sum(sum(sum(x<=value for x,k in credits[j]) for j,value in enumerate(v))
                    for v in use.values()) if adjust else 0
        for case,p in cases.items():
            low,high=map(sum,zip(*p))
            if cap is not None:
                if not low<=cap<=high:
                    continue
                x=p[2][0]+cap-low
                p=p[:2]+[(x,x)]+p[3:]
            eligible+=1
            trials+=len(use)+repeats
            fixed=sum(x for j,(x,y) in enumerate(p) if j!=2)
            def record(cost,slot,j=None,off=0,value=0):
                nonlocal best,winners
                if best is not None and best<cost:
                    return
                if best!=cost:
                    best=cost
                    winners=[]
                a,b=p[2]
                if omit!=2:
                    before=observed[2]+(value if j==2 else 0)
                    a=b=min(max(a,before),b)
                changed=[h for h,e in enumerate(errors) if e and h!=j]
                if j is not None and cost>total-errors[j]:
                    changed.append(j)
                winners.append((case,slot,j,off,value,fixed+a,fixed+b,tuple(sorted(changed))))
            for slot,v in use.items():
                observed=v if branch=='bua' else [rises[j]-amount for j,amount in enumerate(v)]
                errors=[max(0,lo-x,x-hi) if j!=omit else 0
                        for j,((lo,hi),x) in enumerate(zip(p,observed))]
                total=sum(errors)
                record(total,slot)
                if not adjust:
                    continue
                # The adjustment subtracts one observed positive credit from
                # the Phimai line, with no negative residual permitted.
                for j,e in enumerate(errors):
                    if total-e>best:
                        continue
                    a,b=p[j]
                    for value,offset in credits[j]:
                        if value>v[j]:
                            break
                        x=observed[j]+value
                        score=total-e+max(0,a-x,x-b)
                        record(score,slot,j,offset,value)
        check(winners)
        test=len(tests)+1
        tests.append(dict(id=B,test=test,branch=branch,target=target,allow_credit=int(adjust),
            through=dates[n-1],omit=dates[omit] if omit is not None else '',lines=len(use),
            cases=eligible,trials=trials,min_error_satang=best,ties=len(winners),
            exact_totals=0 if best else count_amounts((x[5],x[6]) for x in winners)))
        for case,slot,j,off,value,lo,hi,changed in winners:
            matches.append(dict(id=B,test=test,case=case,line_slot=slot,
                offset_slot=off or '',offset_period=dates[j] if j is not None else '',
                offset_satang=value or '',bua_low_satang=lo,bua_high_satang=hi,
                changed=show(dates[h] for h in changed)))
    for branch,adjust in [('bua',False),('phimai',False),('phimai',True)]:
        for target in ('free','printed','dga'):
            compare(branch,target,adjust)
    compare('bua',n=13)
    for j in range(12):
        compare('bua',omit=j)

    # August debit as net. Both modeled net components must sum to the
    # October opening less other assets. No later credits enter this test.
    draft,=[r for r in read('drafts') if r['id']==U]
    check(draft['retention_pct']=='10')
    weights=tuple(int(x[:-1]) for x in draft['weights'].replace('|',' ').split())
    inp={(r['period'],r['item']):r for r in read('stage_inputs') if r['id']==U}
    aug=int(inp['2021-08','construction']['debit_satang'])
    opening=int(inp['2021-10','construction']['opening_satang'])
    opening_net=opening-int(inp['2021-10','other_assets']['opening_satang'])
    def net(x):
        return (9*x+5)//10
    def pair(x):
        return 0<x<opening and net(x)+net(opening-x)==opening_net
    first,=[x for x in range(10*aug//9-2,10*aug//9+3) if net(x)==aug and pair(x)]
    @lru_cache(None)
    def partitions(rest,sums):
        if len(sums)==1:
            return {(rest,)} if sum(rest)==sums[0] else set()
        out=set()
        for length in range(1,len(rest)):
            for block in set(combinations(rest[:-1],length)):
                if sum(block)!=sums[0]:
                    continue
                nxt=list(rest)
                for w in block:
                    nxt.remove(w)
                for tail in partitions(tuple(nxt),sums[1:]):
                    out.add((block,)+tail)
        return out
    def later_min(block,rise):
        # Reduce the largest stages first, leaving at least one satang per stage.
        diff=unit[U]*sum(block)-rise
        check(diff>=0 and rise>=len(block))
        for k,w in enumerate(sorted(block,reverse=True)):
            if not diff:
                return k
            diff=max(0,diff-unit[U]*w+1)
        check(not diff)
        return len(block)
    early=[]
    for r in read('boundary_paths'):
        balances=tuple(map(int,r['balances_satang'].replace('|',' ').split()))
        q=tuple(map(int,r['shares_pct'].replace('|',' ').split()))
        check(len(q)==len(balances)==13 and balances[0]==opening)
        rises_u=tuple(b-a for a,b in zip((0,)+balances,balances))
        check(all((a>0)==(b>0) and b>=0 for a,b in zip(q,rises_u)))
        options=partitions(weights,tuple(x for x in q if x))
        after=[x for x in rises_u[1:] if x]
        exact=[]
        shifts=[]
        split=[]
        for grouping in options:
            other=sum(later_min(block,y) for block,y in zip(grouping[1:],after))
            block=grouping[0]
            check(len(block)<=2 and other==1 and unit[U]*sum(block)>opening)
            if len(block)==1:
                split.append(min(first,opening-first))
                continue
            for a,b in {block,block[::-1]}:
                left,right=unit[U]*a,unit[U]*b
                if first<=left and opening-first<=right:
                    cuts=other+int(first<left)+int(opening-first<right)
                    exact.append((cuts,a,b))
                # Just one reduced stage remains available before the opening.
                # Thus one of the two sides must equal its nominal value.
                for x in {left,opening-right}:
                    if not 0<x<opening or x>left or opening-x>right:
                        continue
                    if pair(x):
                        shifts.append((abs(net(x)-aug),net(x),x,a,b))
                    # Alternatively allow one adjusted stage to cross the
                    # August boundary, without changing either early net.
                    split.append(min(first,x-first) if first<x else min(first-x,opening-first))
        opt=min(shifts) if shifts else ('',)*5
        fewest=min((x[0] for x in exact),default='')
        check(options and split and (opt[0]==0)==(fewest==2))
        early.append(dict(id=U,case=int(r['case']),opening_pct=q[0],june_pct=q[9],
            opening_gross_satang=opening,opening_net_satang=opening_net,august_net_satang=aug,
            august_gross_satang=first,after_opening_satang=unit[U]*(100-q[0])+opening,
            min_reduced_stages=fewest,exact_orders=show('%s+%s'%(a,b) for _,a,b in sorted(set(exact))),
            min_net_shift_satang=opt[0],nearest_net_satang=opt[1],nearest_gross_satang=opt[2],
            nearest_first_pct=opt[3],nearest_second_pct=opt[4],min_split_piece_satang=min(split)))
    check(len(early)==16)
    summaries=[]
    def summary(label,predicate):
        keep=[x for x in early if predicate(x)]
        summaries.append(dict(id=U,rule=label,paths=len(keep),
            balance_vectors=len({r['balances_satang'] for r in read('boundary_paths')
                                if int(r['case']) in {x['case'] for x in keep}}),
            dga_after_opening=sum(x['after_opening_satang']==int(ref[U]['dga_satang']) for x in keep),
            cases=show(x['case'] for x in keep)))
    summary('baseline',lambda x:True)
    summary('whole_two',lambda x:x['min_reduced_stages']==2)
    summary('whole_three',lambda x:x['min_reduced_stages'] in (2,3))
    summary('split_two',lambda x:x['min_split_piece_satang']!='')
    return dict(line_tests=tests,line_matches=matches,opening_tests=summaries,opening_matches=early)


def verify_amounts(base):
    from pathlib import Path
    import csv
    counts={}
    for name,rows in amount_rows24(base).items():
        with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            expected=[list(rows[0])]+[list(map(str,r.values())) for r in rows]
            if list(csv.reader(f))!=expected:
                raise ValueError('Office amount comparison mismatch in '+name)
        counts[name]=len(rows)
    return counts


if __name__=='__main__':
    from pathlib import Path
    print(verify_amounts(Path(__file__).resolve().parent))

def filings24(base):
    """Enumerate omissions against fixed public tables. All currency in satang."""
    import csv
    from pathlib import Path
    def need(cond, desc):
        if not cond:
            raise ValueError("Filing evidence mismatch in " + desc)
    def keyed(stem, count):
        with (Path(base)/(stem+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            rows=list(csv.DictReader(f))
        by_id={r['id']:r for r in rows}
        need(len(by_id)==len(rows)==count, stem)
        return by_id
    register=keyed('registers',274)
    amounts=keyed('hidden_prices',265)
    pos=keyed('position_checks',274)
    kind=keyed('overlap_inputs',695)
    report=keyed('report_check',6)
    order=keyed('row_order',6)
    collectors=keyed('collector_checks',5)
    sa,toner='62087576777','66037298094'
    openings=[]
    # Date, recipient count, filing count, floor and digest transcribed from the two PDFs.
    for i,doc,date,rec,n,low,digest in [
        (sa,3,'2019-09-06',32,8,147660000,'67c806768632818711cddd1a56702905f903643ad8092a0d48d9313bd374299e'),
        (toner,4,'2023-05-10',9,2,1572880000,'bf9f507b76063af8ea69404d6fc921dcf0164cba9898b7efe240a4d11b6964a0')]:
        r,c,j,o=register[i],collectors[i],report[i],order[i]
        need(digest==r['sha256'] and date==r['submission_date'] and
             str(n)==r['listed']==r['passed']==c['filings']==j['known_filings']==o['filings']
             and int(c['recipients'])==rec and c['reference_in_filing_view']=='absent'
             and str(n-1)==c['named']==j['offer_rows']==o['visible']
             and j['award_key_in_offers']=='no' and o['filing_blank_slot']=='1'
             and o['confirmed_receipt_links']=='0' and pos[i]['scope']=='unlinked'
             and i not in amounts and str(low)==j['award_satang']==r['award_satang'],i)
        visible=int(j['minimum_visible_satang'])
        need(visible>low, i)
        openings.append(dict(id=i,filed=date,closes='16:30',recipients=rec,filings=n,
            minimum_satang=low,visible_min_satang=visible,gap_satang=visible-low,
            document=doc,sha256=digest,source=r['source_url']))

    # The full comparison tables have a unique minimum in each project. In two cases
    # the selected price is higher. These positions are extra transcriptions, not
    # derivable from the aggregate price table alone. See the independent audit.
    different={'63117048046':1,'65087591309':2}
    summaries={}
    cases=[]
    for i,r in sorted(amounts.items()):
        n=int(r['n'])
        if r['method']!='EB' or n<2 or r['n']!=r['passed']:
            continue
        t=pos[i]
        k=kind[i]
        need(t['scope']=='single_lot' and t['price_test']=='observed'
             and t['listed']==t['passed']==r['n']==register[i]['listed']==register[i]['passed']
             and t['method']==k['method']==register[i]['method']=='EB',i)
        selected=int(t['marked_slot'])
        marked=int(r['marked_offer_satang'])
        agreed=int(r['agreed_satang'])
        rest=int(r['remaining_min_satang'])
        need(1<=selected<=n and 0<agreed<=marked and rest>0 and marked!=rest and
             (marked>rest)==(i in different) and int(register[i]['award_satang'])==agreed,i)
        floor=min(marked,rest)
        lowest=different.get(i,selected)
        need(1<=lowest<=n and (lowest==selected)==(marked==floor),i)
        screens={}
        for label in ['agreement','minimum','both']:
            # Removing a nonselected row always leaves the selected amount.
            # In this corpus if the agreement is strictly below the selected price
            # it is also strictly below all other prices, so no second minimum is needed.
            need(agreed==marked or agreed<rest, i)
            hits=[]
            for slot in range(1,n+1):
                a=(agreed<rest if slot==selected else agreed<marked)
                m=slot==lowest
                if {'agreement':a,'minimum':m,'both':a and m and agreed==floor}[label]:
                    hits.append(slot)
            screens[label]=hits
        if marked!=agreed or marked!=floor:
            cases.append(dict(id=i,kind=k['project_kind'],filings=n,selected_slot=selected,
                minimum_slot=lowest,minimum_satang=floor,marked_satang=marked,agreed_satang=agreed,
                agreement_slots='|'.join(map(str,screens['agreement'])),
                minimum_slots='|'.join(map(str,screens['minimum'])),both_slots='|'.join(map(str,screens['both']))))
        summaries[i]=(n,selected,screens)
    need(len(summaries)==93 and len(cases)==9 and set(different)<=set(summaries),'comparison coverage')
    tests=[]
    for group,num,trade,unit in [
            ('all',0,'',''),('works',0,'works',''),('goods',0,'goods',''),('services',0,'service',''),
            ('two',2,'',''),('eight',8,'',''),('two_goods',2,'goods',''),
            ('two_goods_unit',2,'goods',kind[toner]['unit_tag']),('works_unit',0,'works',kind[sa]['unit_tag']),
            ('eight_works_unit',8,'works',kind[sa]['unit_tag'])]:
        subset=[v for i,v in summaries.items() if (not num or v[0]==num)
                and (not trade or kind[i]['project_kind']==trade)
                and (not unit or kind[i]['unit_tag']==unit)]
        for label in ['agreement','minimum','both']:
            hits=[(s,slot) for n,s,sc in subset for slot in sc[label]]
            tests.append(dict(stratum=group,screen=label,projects=len(subset),masks=sum(v[0] for v in subset),
                matches=len(hits),hidden_selected=sum(s==slot for s,slot in hits),
                hidden_other=sum(s!=slot for s,slot in hits),first_matches=sum(slot==1 for s,slot in hits),
                first_selected=sum(s==slot==1 for s,slot in hits),first_other=sum(slot==1 and s!=1 for s,slot in hits)))

    preview='ef67c145bee32ae51e49f799c087362bdc0e1ab80bcbb201faae5618d7309362'
    success='b815d98bce67b48531825bbfc0d784a8742b76aad45ffc8d5a3718d419ea28c4'
    guides=[]
    def guide(label,revision,pages,url,digest,shot=''):
        guides.append(dict(guide=label,revision=revision,reading=pages[0],pdf_pages=pages[1],
            source=url if 'topic-detail' in url else url+'#page='+pages[1].split('-')[0],sha256=digest,rgb_sha256=shot))
    older='https://fth0.com/uppic/41106799/ita/ita_41106799_1_20220914-170553.pdf'
    older_sha='f98da0abd229b3eaf6abf0ca8c985b3c05b670d53e7d59d72ef58903135fdc41'
    guide('supplier_earlier','',('preview_unnumbered','75'),older,older_sha)
    guide('supplier_earlier','',('completed_numbered','85'),older,older_sha)
    circle='https://www.moc.go.th/file/get/1.202303089b108134c971d0062ac89ee2023ab038145614.pdf'
    circular_sha='d0836cbfb91762d82fc9242be114ae8d390f61b2f4abfdd422c0d34e30e5ff6a'
    guide('cgd_128','2023-03-01',('recipients_and_hours','1'),circle,circular_sha)
    guide('cgd_128','2023-03-01',('prior_publication_exception','2'),circle,circular_sha)
    for rev,first,last,url,digest in [
        ('2023-03-30','51','55','https://infocenter.oic.go.th/สำนักงานคลังจังหวัดนครศรีธรรมราช/topic-detail.php?conid=5838849',
         '9cb63ab0efa9d0066f45c15dd2cc57789b0e5cebdb762508bc7244a84d3390a7'),
        ('2023-04-10','43','48','https://infocenter.oic.go.th/สำนักงานคลังจังหวัดสมุทรสงคราม/topic-detail.php?conid=4453722',
         '887a98a30ac00e1f3ad6d469f60c55ca0ec5ce40d36c5c805705bdf1a5109a26')]:
        guide('joint_venture' if rev=='2023-04-10' else 'supplier_later',rev,('preview_numbered',first),url,digest,preview)
        guide('joint_venture' if rev=='2023-04-10' else 'supplier_later',rev,('success_and_pending',last),url,digest,success)
    return dict(opening_floor=openings,mask_tests=tests,mask_cases=cases,filing_guides=guides)


def verify_filings(base):
    import csv
    from pathlib import Path
    counts={}
    for name,rows in filings24(base).items():
        with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            actual=csv.reader(f)
            expected=[list(rows[0])]+[list(map(str,r.values())) for r in rows]
            if list(actual)!=expected:
                raise ValueError("Filing table mismatch in "+name)
        counts[name]=len(rows)
    return counts


if __name__=='__main__':
    from pathlib import Path
    print(verify_filings(Path(__file__).resolve().parent))

def verify_timing24(folder):
    import csv
    from datetime import date,datetime,timedelta,timezone
    def read(n):
        with (folder/(n+'.csv')).open(encoding='utf-8-sig',newline='') as a:
            return list(csv.DictReader(a))
    def need(condition):
        if not condition:raise ValueError('Archive, date or method invariant')
    bkk=timezone(timedelta(hours=7))
    seen=set()
    def verify_clock(x,day):
        t=datetime.fromisoformat(x['modified'])
        need(t.utcoffset()==timedelta(hours=7))
        need(int(x['day_gap'])==(t.astimezone(bkk).date()-date.fromisoformat(day)).days)
        need(len(bytes.fromhex(x['sha256']))==32 and x['sha256'] not in seen)
        seen.add(x['sha256'])
    lines=read('outage_index')
    need(len(lines)==64 and len({x['record']for x in lines})==64)
    for x in lines:
        need(x['index_day']==x['printed'] and x['printed'][5:] in ('09-29','09-30') and x['printed'][:4]in('2025','2026'))
        need(int(x['links'])==1+(x['record']=='610420'))
        need(x['url'].startswith('https://excise.go.th/') and 'uatucm'+x['record'] in x['url'].lower())
        verify_clock(x,x['printed'])
    old={x['record']:x for x in read('excise_notices')}
    other=read('source_clocks')
    need(len(other)==13 and {r['record']for r in other}==set(old))
    for x in other:
        a=old[x['record']]
        need((x['document_day'],x['listing'],x['sha256'])==(a['document_day'],a['web_day'],a['sha256']))
        if x['pdf_time']:need(datetime.fromisoformat(x['pdf_time']).tzinfo is not None)
        verify_clock(x,x['document_day'])
    stats=read('date_checks')
    need([x['period']for x in stats]==['2025','2026','other13'])
    for s in stats:
        sl=other if s['period']=='other13'else [a for a in lines if a['printed'].startswith(s['period'])]
        lags=[int(r['day_gap']) for r in sl]
        need([int(s[i])for i in ('links','files','same','later','earlier','max_days')]==[sum(int(q.get('links',1))for q in sl),len(lags),lags.count(0),sum(i>0 for i in lags),sum(i<0 for i in lags),max(lags)])
    packs=read('package_clocks')
    need([x['stage']for x in packs]==['reference','draft','invitation'])
    for x in packs:
        stamp=datetime.fromisoformat(x['created_utc'])
        need(stamp.utcoffset()==timedelta(0) and stamp.astimezone(bkk).isoformat(timespec='milliseconds')==x['local_time'])
        need(stamp.astimezone(bkk).date()<date(2026,10,1) and int(x['bytes'])>0)
        if x['terms_created']:need(datetime.fromisoformat(x['terms_created'])<stamp)
    a,b=packs[1:]
    need(a['sha256']!=b['sha256'] and a['terms_hash']!=b['terms_hash'] and a['attachment_hash']==b['attachment_hash'] and len(a['attachment_hash'])==64)
    need(datetime.fromisoformat(b['created_utc'])-datetime.fromisoformat(a['created_utc'])==timedelta(milliseconds=634))
    need({r['doc']:r['effective']for r in read('transition_sources')}=={'656':'2025-09-29','298':'2026-05-05'})
    tests=read('mask_tests')
    for t in tests:
        for k in ('','first_'):
            need(int(t[k+'matches'])==int(t[k+'hidden_selected' if not k else 'first_selected'])+int(t['hidden_other' if not k else 'first_other']))
    print('PASS 64 year-end documents, 13 comparator timestamps, three archive objects, two official sources and omission counts. Source authentication is separate.')
if __name__=='__main__':
    from pathlib import Path
    verify_timing24(Path(__file__).resolve().parent)


"""Recalculate both construction countertests in integer satang. No network."""
from pathlib import Path
import csv, hashlib

PIN = {
    'boundary_paths': 'd32e6826a36ec7b87e7ea359d1125c7b06c24577b3de8b9d857e70c9d4886a3e',
    'stage_check': 'c17618f81dfbdb299a8c844d230b9c43d8e0c9e72904cb4a29d566ba3446cbe1',
    'drafts': '7de48a35e1ba9182941dcb1581b5dea8b8dc5fbb767c5f7ee29627057da445b3',
    'office_choices': 'a42f620c1afb75cdf7a9d76ca9164e8d72947f10539209d481801274131b022e',
    'stage_inputs': '0e2407d521ed84c160769ec3ae2847d375b42661b00bf23e76f46129aa46aafc',
    'office_stocks': '1b5b9c1bdedf4ed1e2c30df0d26a633be78c7f1048a459925a0de8516949be3c',
    'office_periods': '370b88dd9c0f03f4f88885202ec06178aff6805e2926f1b63c12a2e680b47f93',
    'paired_balances': '7d91cc117c940b4c895dc85136e2ee3248e6a5e49fd29fb23b46d9fcf5028fae',
    'clearing_inputs': 'a3f695451770f8468496ae23b541d1af5dd4ed9014b8ab705d67cfefe97495d8',
}

def require(value, why):
    if not value:
        raise ValueError(why)


def table(base, name):
    path = Path(base) / (name + '.csv')
    if name in PIN:
        require(hashlib.sha256(path.read_bytes()).hexdigest() == PIN[name], name)
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, strict=True))


def derive(base, data):
    # The two small transcriptions use positive magnitudes, with a fixed balance side.
    b, u = '61077369414', '63107292670'
    months = sorted(r['period'] for r in table(base, 'office_periods')
                    if r['unit'] == 'Udon' and '2021-10' <= r['period'] <= '2022-09')
    require(len(months) == 12, 'months')
    flows = {(r['id'], r['line']): r for r in table(base, 'office_choices')}
    rows = {(r['period'], r['item']): r for r in table(base, 'stage_inputs') if r['id'] == u}
    stocks = {(r['period'], r['item']): r for r in table(base, 'office_stocks') if r['id'] == u}
    def value(row, field):
        return int(row[field + '_satang'])
    def signed(month, item, field):
        row = stocks[month, item]
        return value(row, field) * (-1 if row[field + '_side'] == 'credit' else 1)
    def ledgers(key, who, dates):
        result = {}
        for r in table(data, key):
            m, gl = r['period'], r['gl']
            a, d, c, z = [value(r, x) for x in ('opening', 'debit', 'credit', 'closing')]
            require(a + (d-c if r['side']=='debit' else c-d) == z, (m, gl))
            if m in dates:
                for col, amount in [('C',c),('D',d)]:
                    observed = flows[who,'g'+gl+col]['m%02d_satang' % (dates.index(m)+1)]
                    require(int(observed)==amount, (gl, m, col))
            result[m, gl] = (a,d,c,z)
        return result
    ud = ledgers('paired_balances', u, months)
    kh = ledgers('clearing_inputs', b, ['']*12 + ['2019-10'])
    asset, liability, receipt = '1213010199','2112010199','2101010103'
    # Keep the August excess separate. Ignore no missing September entries.
    reserve = value(rows['2021-08','other_guarantees'], 'closing')
    first = ud[months[0],asset][0]
    require(ud[months[0],liability][0] - reserve == first, 'opening excess')
    net = value(rows[months[0],'construction'],'opening') - first
    projections = {}
    for i, m in enumerate(months[:-1]):
        net += value(rows[m,'investment'],'credit')
        reserve -= ud[m,liability][1]
        for code in 'ABCD':
            t, side, col = (m,'closing',3) if code in 'AB' else (months[i+1],'opening',0)
            clearing = signed(t,'construction_clearing',side)
            gross = signed(t,'construction',side) + (clearing if code in 'AC' else 0)
            h = ud[t,asset][col]
            require(h == ud[t,liability][col]-reserve, (m,code,'pair'))
            projections[m,code] = (gross,h,net,ud[t,receipt][col],max(0,-clearing))
    last = months[-1]
    require(ud[last,asset][2] == ud[last,liability][1] ==
            ud[last,asset][0]+ud[last,liability][2], 'release pair')
    rate, = (int(r['retention_pct']) for r in table(base,'drafts') if r['id']==u)
    paths = [['id','case','dga_after_opening','paired_options','pair_error_satang',
              'cross_report_error_satang','pair_misses','receipt_shortfall_satang',
              'receipt_misses','with_clearing_shortfall_satang','next_only_misses',
              'round_retention_error_satang']]
    for p in table(base,'boundary_paths'):
        amounts = list(map(int,p['balances_satang'].split('|')))
        options, bad, shortage, next_bad = [], [], [], []
        pair = loose = strict = extended = other_round = 0
        for j, m in enumerate(months[:-1]):
            g = amounts[j+1]
            hold = g-(g*(100-rate)+50)//100
            alternate = (g*rate+50)//100
            obs = {c:projections[m,c] for c in 'ABCD'}
            same = {c:r for c,r in obs.items() if r[0]==g}
            require(''.join(same) == p['sources'].split()[j], (p['case'],m))
            exact = ''.join(c for c,r in same.items() if r[1]==hold)
            options.append(exact or '-')
            if not exact: bad.append(m)
            if not set(exact).intersection('CD'): next_bad.append(m)
            pair += min(abs(r[1]-hold) for r in same.values())
            loose += min(abs(r[1]-hold) for r in obs.values())
            other_round += min(abs(r[1]-alternate) for r in same.values())
            def gap(r, extra):
                _, _, proxy, capacity, clear = r
                return max(0, g-proxy-capacity-(clear if extra else 0))
            required = min(gap(r,False) for r in same.values())
            if required: shortage.append(m)
            strict += required
            extended += min(gap(r,True) for r in same.values())
        paths.append([u,p['case'],p['dga_first'],'|'.join(options),pair,loose,
                      '|'.join(bad),strict,'|'.join(shortage),extended,'|'.join(next_bad),other_round])
    # October hypotheses pair equal removals from clearing and GR/IR.
    oct_m, nov_m = '2019-10','2019-11'
    _, total, mirror, _ = kh[oct_m,'1205040102']
    _, work, _, _ = kh[oct_m,'1211010101']
    opening, debit, credit, outstanding = kh[oct_m,receipt]
    require(total==mirror and not opening and kh[nov_m,receipt]==(outstanding,outstanding,0,0),
            'Khorat carry')
    ap = '2101010102'
    prior = sum(int(flows[b,'g1205040102D']['m%02d_satang'%j]) for j in range(1,13))
    stage, = (r for r in table(base,'stage_check') if r['id']==b)
    lower = max(0,debit-kh[oct_m,ap][2],total-outstanding)
    upper = min(total,debit,credit)
    tests = [['id','benchmark','prior_satang','final_satang','group_satang','offset_satang',
              'offset_floor_satang','offset_cap_satang','october_fit','work_shortfall_satang',
              'other_open_satang','november_ap_shortfall_satang','office_ap_shortfall_satang']]
    for tag, target in [('printed',value(stage,'printed')),('dga',value(stage,'dga')),
                        ('award',value(stage,'result_winner')),('max_ap',prior+kh[nov_m,ap][2])]:
        y = target-prior
        offset = total-y
        tests.append([b,tag,prior,target,y,offset,lower,upper,int(lower<=offset<=upper),
                      max(0,y-work),outstanding-y if outstanding>=y else '',
                      max(0,y-kh[nov_m,ap][2]),max(0,outstanding-kh[nov_m,ap][2])])
    return {'paired_paths':paths, 'clearing_flows':tests}


def verify_amounts25(base):
    base = Path(base)
    for name, expected in derive(base,base).items():
        with (base/(name+'.csv')).open(encoding='utf-8-sig',newline='') as stream:
            actual = list(csv.reader(stream, strict=True))
        require(actual == [list(map(str,row)) for row in expected], name)
    return {name:len(table(base,name)) for name in ("paired_balances","paired_paths","clearing_inputs","clearing_flows")}


if __name__=='__main__':
    verify_amounts25(Path(__file__).resolve().parent)
    print('Verified paired balances, paths, clearing inputs and flows.')

"""Replay filing and offer omissions using only released CSVs and Python stdlib."""
def filings25(base):
    import csv
    from pathlib import Path
    from math import factorial
    from collections import Counter
    def need(ok, where):
        if not ok:
            raise ValueError('Filing replay failed for '+where)
    def read(stem,count):
        with (Path(base)/(stem+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            rows=list(csv.DictReader(f))
        need(len(rows)==count and all(None not in r and None not in r.values() for r in rows),stem)
        return rows
    def index(stem,count):
        rows={r['id']:r for r in read(stem,count)}
        need(len(rows)==count,stem+' key')
        return rows
    sa,toner='62087576777','66037298094'
    orders=index('row_order',6)
    openings=index('opening_floor',2)
    prices=index('hidden_prices',265)
    registers=index('registers',274)
    positions=index('position_checks',274)
    kinds=index('overlap_inputs',695)
    slots=read('archived_slots',8)
    bounds=[]
    need(set(openings)=={sa,toner},'targets')
    for i in (sa,toner):
        o=orders[i]
        n=int(o['filings'])
        blank=int(o['filing_blank_slot'])
        valid=set(range(1,n+1))
        printed=list(map(int,o['printed_slots'].split()))
        evaluated=list(map(int,o['evaluation_slots'].split()))
        op=openings[i]
        need(blank==1 and n==(8 if i==sa else 2) and
             n-1==int(o['visible'])==len(printed)==len(evaluated)
             and set(printed)==set(evaluated)==valid-{blank}
             and o['confirmed_receipt_links']=='0' and o['role']=='unnamed'
             and op['filings']==str(n)==registers[i]['passed']==registers[i]['listed']
             and op['minimum_satang']==registers[i]['award_satang']
             and int(op['visible_min_satang'])>int(op['minimum_satang'])
             and positions[i]['scope']=='unlinked' and i not in prices,i)
        scenarios=[('all_visible',n-1,0),('one_change',0,1),('unrestricted',0,n-1)]
        if i==sa:
            need([int(r['archived_filing']) for r in slots]==list(range(1,n+1))
                 and all(r['id']==sa and r['filed']==op['filed'] for r in slots)
                 and [r['key_support'] for r in slots]==['contract','offer','label_only','label_only']+['offer']*4
                 and [int(r['archived_filing']) for r in sorted(slots[1:],key=lambda r:int(r['printed_offer']))]==printed,
                 'archived positions')
            held=sum(r['key_support']=='offer' for r in slots)
            scenarios.extend([('key_pairs_one_change',held,1),('key_pairs_free_labels',held,n-1-held)])
        for model,held,budget in scenarios+[('allow_repeat',n-1,0)]:
            # Visible pairs are suggested matches, with no position assumed for the omitted offer.
            free=n-held
            if model=='allow_repeat':
                maps,at_blank,destinations=n,1,n
            elif budget==0:
                maps,at_blank,destinations=1,1,1
            elif budget==1:
                maps,at_blank,destinations=free,1,free
            else:
                maps,at_blank,destinations=factorial(free),factorial(free-1),free
            bounds.append(dict(id=i,model=model,filings=n,held_visible=held,max_visible_changes=budget,
                repeated_slot='allowed' if model=='allow_repeat' else 'no',maps=maps,
                maps_to_blank=at_blank,possible_slots=destinations))
    strata=['all','works','goods','service','two','eight','two_goods','two_goods_unit','works_unit','eight_works_unit']
    rules=['all_pairs','first_filing','same_row','both_first']
    totals={(g,k):Counter() for g in strata for k in rules}
    for i,p in prices.items():
        if p['method']!='EB' or int(p['n'])<2 or p['passed']!=p['n']:
            continue
        n=int(p['n'])
        s=positions[i]
        reg=registers[i]
        sel,row=int(s['marked_slot']),int(s['marked_row'])
        sequence=s['offer_to_filing'].split()
        need(s['scope']=='single_lot' and s['price_test']=='observed' and
             reg['method']==s['method']==kinds[i]['method']=='EB' and
             s['passed']==s['listed']==reg['listed']==reg['passed']==p['n'] and
             len(sequence)==n and set(sequence)=={'F'+str(j) for j in range(1,n+1)}
             and 1<=row<=n and sequence[row-1]=='F'+str(sel),i+' order')
        marked,other,agreed=map(int,(p['marked_offer_satang'],p['remaining_min_satang'],p['agreed_satang']))
        # In these records the agreement never exceeds the marked price and
        # a distinct lower nonselected price never equals the agreement.
        need(0<agreed<=marked and int(reg['award_satang'])==agreed
             and other>0 and marked!=other and agreed!=other,i+' amounts')
        accept=agreed==marked<other
        kind=kinds[i]['project_kind']
        unit=kinds[i]['unit_tag']
        samegoods=kind=='goods' and unit==kinds[toner]['unit_tag']
        sameworks=kind=='works' and unit==kinds[sa]['unit_tag']
        groups=['all',kind]
        if n==2:
            groups.append('two')
            if kind=='goods': groups.append('two_goods')
            if samegoods: groups.append('two_goods_unit')
        if n==8:
            groups.append('eight')
            if sameworks: groups.append('eight_works_unit')
        if sameworks: groups.append('works_unit')
        # Price-only test depends on which offer is omitted, independently of
        # which filing label is hidden. Count all feasible filing masks.
        for g in groups:
            for rule,trials,candidates in [
                ('all_pairs',n*n,range(1,n+1)),('first_filing',n,[1]),
                ('same_row',n,[row]),('both_first',1,[1] if row==1 else [])]:
                t=totals[g,rule]
                t['projects']+=1
                t['pairs']+=trials
                if accept:
                    t['price_matches']+=len(candidates)
                    t['same_filing']+=int(sel in candidates)
                    t['different_filing']+=len(candidates)-int(sel in candidates)
    replay=[]
    for (g,k),t in totals.items():
        replay.append(dict(stratum=g,rule=k,projects=t['projects'],pairs=t['pairs'],price_matches=t['price_matches'],
            same_filing=t['same_filing'],different_filing=t['different_filing'],
            equal_sets=t['same_filing'],one_replacement=t['different_filing']))
    need(totals['all','all_pairs']['projects']==93 and totals['all','all_pairs']['same_filing']==84,
         'comparison population')
    # Manual transcription of page 1 in the two archived CGD circulars.
    sources=[
        dict(circular=510,issued='2024-08-28',page=1,prior_practice='minimum_without_names',
             action='stop_summary',stated_start='2024-09-02',storage_date_printed='2024-04-03',
             listing='https://infocenter.oic.go.th/สำนักงานคลังจังหวัดเชียงใหม่/topic-detail.php?conid=5914106',
             sha256='7090252df44cabf7a4285fa4318f3958ae29651eb127500656fadb632a589317'),
        dict(circular=536,issued='2024-09-06',page=1,prior_practice='cites_510',
             action='rescind_510_continue_summary',stated_start='',storage_date_printed='2023-04-03',
             listing='https://www.moc.go.th/th/content/category/detail/id/2/cid/36/iid/7870',
             sha256='d65afbff8f2c1ee0f92f3dee12aa95e30c93306025ea1892e23f5c2ea36d5c3a')]
    return dict(filing_bounds=bounds,filing_replay=replay,filing_sources=sources)


def verify_filings25(base):
    import csv
    from pathlib import Path
    counts={}
    for name,rows in filings25(base).items():
        with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            records=list(csv.reader(f))
        if records!=[list(rows[0])]+[list(map(str,r.values())) for r in rows]:
            raise ValueError('Filing evidence mismatch in '+name)
        counts[name]=len(rows)
    return counts


if __name__=='__main__':
    from pathlib import Path
    print(verify_filings25(Path(__file__).resolve().parent))

def archive25(base):
    from pathlib import Path
    from datetime import date,datetime,timedelta
    from collections import Counter
    import csv
    def rd(n):
        with (Path(base)/(n+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
    def need(v):
        if not v:raise ValueError('Award index invariant')
    rows=rd('award_rows');docs=rd('document_times')
    by={r['target']:r for r in docs}
    used=Counter(r['target']for r in rows if r['target'])
    need(len(rows)==764 and len(by)==len(docs)==len({x['sha256']for x in docs})==755)
    need(set(by)==set(used))
    for i,r in enumerate(rows,1):
        need(int(r['position'])==i and date.fromisoformat(r['index_day']).year in range(2023,2027))
        g=int(r['title_group']);need(0<g<=i and rows[g-1]['index_day']==r['index_day'])
        need(int(r['anchors'])==int(r['labelled'])+bool(r['empty_anchor']))
        need(bool(r['target'])==bool(int(r['labelled'])))
        if r['empty_anchor']:need(r['empty_anchor']in used)
    for k,r in by.items():
        need(used[k]==int(r['links']) and k in r['url'] and r['url'].startswith('https://excise.go.th/'))
        need(len(bytes.fromhex(r['sha256']))==32 and r['format']in ('pdf','xdw','nonstandard_pdf'))
        need(datetime.fromisoformat(r['modified_th']).utcoffset()==timedelta(hours=7))
    need({r['target'] for r in rd('link_review')}=={k for k,n in used.items() if n>1})
    for pair in rd('link_review'):
        p,q=[r for r in rows if r['target']==pair['target']]
        need((p['index_day'],q['index_day'],p['position'],q['position'])==(pair['first_day'],pair['second_day'],pair['first_row'],pair['second_row']))
        if pair['alternate']:
            alt=rows[int(pair['alternate_row'])-1]
            need(alt['title_group']==q['title_group'] and alt['target']==pair['alternate'] and alt['target']!=p['target'])
    checks=[];exceptions=[]
    for year in ('all','2023','2024','2025','2026'):
        sl=[r for r in rows if year=='all' or r['index_day'].startswith(year)]
        targets=[r['target'] for r in sl if r['target']]
        pdf=[r for r in sl if r['target']and by[r['target']]['format']=='pdf']
        gaps=[]
        for r in pdf:
            event=by[r['target']]['modified_th'][:10]
            gap=(date.fromisoformat(event)-date.fromisoformat(r['index_day'])).days
            gaps.append(gap)
            if year=='all' and (gap<0 or gap>180):
                exceptions.append((r['position'],r['target'],r['index_day'],event,gap))
        checks.append(dict(period=year,entries=len(sl),anchors=sum(int(x['anchors'])for x in sl),linked=len(targets),
          distinct_targets=len(set(targets)),pdf_rows=len(pdf),empty=len(sl)-len(targets),server_earlier=sum(i<0 for i in gaps),
          same_day=gaps.count(0),server_later=sum(i>0 for i in gaps),over_180=sum(i>180 for i in gaps)))
    return checks,exceptions

def verify_archive25(base):
    import csv
    from pathlib import Path
    from datetime import date
    panels,flags=archive25(base)
    with (Path(base)/'archive_checks.csv').open(newline='')as f:
        if list(csv.DictReader(f))!=[{k:str(v)for k,v in r.items()}for r in panels]:raise ValueError('Index recount failed')
    with (Path(base)/'date_audit.csv').open(newline='') as f:
        a=list(csv.DictReader(f))
    if [(x['position'],x['target'],x['index_day'],x['modified_day'],int(x['gap_days']))for x in a]!=flags:raise ValueError('Date selection mismatch')
    if len(a)!=12 or sum(x['index_day']!=x['print_day']for x in a)!=11:raise ValueError('Review set mismatch')
    for x in a:
        if (date.fromisoformat(x['modified_day'])-date.fromisoformat(x['print_day'])).days!=int(x['from_print_days']):raise ValueError('Printed date difference')
    print('PASS 764 entries, 755 file targets, 5 repeated destinations and 12 date reviews. Verify the PDF readings at source.')
if __name__=='__main__':
    from pathlib import Path
    verify_archive25(Path(__file__).resolve().parent)

"""Replay conditional monthly posting bounds. Pure standard library, integer satang."""
from pathlib import Path
from hashlib import sha256
import csv

PIN = {
    'stage_check': 'c17618f81dfbdb299a8c844d230b9c43d8e0c9e72904cb4a29d566ba3446cbe1',
    'office_periods': '370b88dd9c0f03f4f88885202ec06178aff6805e2926f1b63c12a2e680b47f93',
    'office_choices': 'a42f620c1afb75cdf7a9d76ca9164e8d72947f10539209d481801274131b022e',
    'office_trace': 'f4c565faac1bce26382d3608cacec08e170d7c5ade19f31dec78f2f798cbe66e',
    'clearing_inputs': 'a3f695451770f8468496ae23b541d1af5dd4ed9014b8ab705d67cfefe97495d8',
    'credit_share': '4f54907da1a188ec37730a3c67c691b9781b0a848fbca2f079a51963e0d59e4f',
    'stage_blocks': 'a8b335517d540ac2c2e61c57a15603773e21d273e7c3d70e75ac113e00afd273',
}


def require(value, message):
    if not value:
        raise ValueError(message)


def table(base, name):
    path = Path(base) / (name + '.csv')
    require(sha256(path.read_bytes()).hexdigest() == PIN[name], name)
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle, strict=True))


def ceiling(credit):
    # Largest integer x with round_half_up(x/107) <= credit.
    require(credit >= 0, 'negative capacity')
    return 107 * credit + 53


def derive(base):
    b, u = '61077369414', '63107292670'
    prices = {r['id']: r for r in table(base, 'stage_check')}
    sources = {(r['unit'], r['period']): r for r in table(base, 'office_periods')}
    flows = {(r['id'], r['line']): r for r in table(base, 'office_choices')}
    months = sorted(m for office, m in sources if office == 'Udon' and '2021-10' <= m <= '2022-09')
    require(len(months) == 12, 'year')
    def series(project, line):
        r = flows[project, line]
        require(r['start'] == ('2021-10' if project == u else '2018-10'), line)
        return [int(r['m%02d_satang' % n]) for n in range(1, 13)]

    limits = [['id','period','receipt_satang','payable_satang','withholding_satang',
               'base_satang','tax_limit_satang','limit_satang','extra_satang']]
    windows = [['id','start','end','rule','extra_satang','gap_satang','shortfall_satang','fit']]
    offsets = [['id','benchmark','rule','group_satang','fine_satang','receipt_limit_satang',
                'payable_limit_satang','tax_limit_satang','limit_satang','shortfall_satang','fit']]
    nov = '2019-11'
    ledger = {r['gl']:r for r in table(base, 'clearing_inputs') if r['period'] == nov}
    gr = int(ledger['2101010103']['debit_satang'])
    ap = int(ledger['2101010102']['credit_satang'])
    # Khorat November lies outside office_choices. GL 2102040106, PDF p.4.
    require(sources['Khorat',nov]['file_sha256'] ==
            'dbfcf1d6251bd307c1f0922c3a72bcd1c957f3457d00bed1e8b3f49ce10ccd54', 'November source')
    wh = 2834529
    limits.append([b,nov,gr,ap,wh,'',ceiling(wh),min(gr,ap,ceiling(wh)),''])
    fine, = (int(r['credit_satang']) for r in table(base, 'office_trace')
             if (r['unit'],r['period'],r['ledger_item']) == ('Khorat',nov,'other_fines'))
    prior = sum(series(b,'g1205040102D'))
    shifted = sum(int(r['outside_dga_satang']) for r in table(base,'credit_share')
                  if r['id']==b and r['outside_dga_satang'])
    for tag,target,allocated in [('printed','printed',prior),('dga','dga',prior),
                                  ('dga_earlier','dga',prior+shifted),('award','result_winner',prior)]:
        group = int(prices[b][target+'_satang']) - allocated
        require(group > fine >= 0, tag)
        for rule,used,adjusted in [('none',0,0),('payable',fine,0),('both',fine,fine)]:
            max_gr, max_ap, max_tax = gr, ap+used, ceiling(wh)+adjusted
            cap = min(max_gr,max_ap,max_tax)
            offsets.append([b,tag,rule,group,used,max_gr,max_ap,max_tax,cap,
                            max(0,group-cap),int(group<=cap)])

    caps, reserved = [], []
    lines = [series(u, line) for line in ('g2101010103D','g2101010102C','g2102040106C','g4307010104C')]
    for m,(gr,ap,wh,amount) in zip(months,zip(*lines)):
        caps.append((gr,ap,ceiling(wh)))
        reserved.append(amount)
        cap = min(caps[-1])
        require(cap >= amount >= 0, m)
        limits.append([u,m,gr,ap,wh,amount,ceiling(wh),cap,cap-amount])
    opening = sum(int(r['observed_satang']) for r in table(base,'stage_blocks')
                  if r['id']==u and int(r['block'])<=2)
    printed = int(prices[u]['printed_satang'])
    require(opening + sum(reserved) == printed, 'baseline')
    gap = int(prices[u]['dga_satang']) - printed
    for start in range(len(months)-1,-1,-1):
        rows = caps[start:]
        for rule, bound in [
            ('joint', sum(min(row) for row in rows)),
            ('no_tax', sum(min(row[:2]) for row in rows)),
            ('pooled', min(map(sum,zip(*rows)))),
            ('active', sum(min(row) if x else 0 for row,x in zip(rows,reserved[start:]))),
        ]:
            extra = bound - sum(reserved[start:])
            windows.append([u,months[start],months[-1],rule,extra,gap,max(0,gap-extra),int(extra>=gap)])
    return {'posting_limits':limits, 'posting_windows':windows, 'posting_offsets':offsets}


def verify_amounts26(base):
    expected = derive(base)
    for name, rows in expected.items():
        with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            actual = list(csv.reader(f,strict=True))
        require(actual == [list(map(str,r)) for r in rows], name)
    return {name:len(rows)-1 for name,rows in expected.items()}


if __name__ == '__main__':
    print(verify_amounts26(Path(__file__).resolve().parent))

"""Replay the comparison of actual empty names in public filing and qualification lists."""
def filing_alignment26(base):
    from pathlib import Path
    import csv,hashlib
    def check(ok,why):
        if not ok:raise ValueError('Filing comparison mismatch in '+why)
    def read(name,count,sha=None):
        f=Path(base)/(name+'.csv')
        if sha:
            check(hashlib.sha256(f.read_bytes()).hexdigest()==sha,name)
        with f.open(encoding='utf-8-sig',newline='')as stream:
            rows=list(csv.DictReader(stream))
        check(len(rows)==count and all(None not in r and None not in r.values() for r in rows),name)
        return rows
    sources=read('source_files',20)
    files={r['object_name']:r['id'] for r in sources if r['dataset']=='ds_001_002'}
    views=read('filing_views',26,'eb801acc22925461fc487ce4bfbdb21b828908ddda7614aaaba246794672fe3e')
    panels=read('filing_controls26',4,'9686608cb5460284211095bcefecbb5d29b75a1227fb0010f96f71013603322b')
    sa,toner='62087576777','66037298094'
    check(len(files)==4 and set(files)=={p['source_file']for p in panels},'source inventory')
    check(len({r['id']for r in views})==26 and not {sa,toner}&{r['id']for r in views},'distinct controls')
    check(len({(r['source_file'],r['data_record'])for r in views})==26,'source positions')
    for p in panels:
        rows=[r for r in views if r['source_file']==p['source_file']]
        check(all(0<int(r['data_record'])<=int(p['projects'])for r in rows),'record number')
        check(int(p['one_contract'])==int(p['controls'])+int(p['targets']) and
              int(p['targets'])==int(files[p['source_file']]==sa),'target exclusion')
        check(len(rows)==int(p['seller_missing_both'])==int(p['seller_missing_filing'])==
              int(p['seller_missing_qualified']) and sum(bool(r['filing_blank'])for r in rows)==int(p['blank_pairs']),'coverage')
    check([sum(int(p[field])for p in panels)for field in ('projects','electronic','four_lists','multiple',
          'one_contract','targets','controls','equal_sizes','seller_once_recipient','blank_pairs')]==
          [7557,5075,4813,4106,3912,1,3911,2685,3903,25],'denominators')
    pairs=[]
    for r in views:
        n,m=int(r['filings']),int(r['qualified'])
        order=list(map(int,r['qualified_order'].split('|')))
        check(2<=n and len(set(order))==len(order)==m<=n and set(order)<=set(range(n+1)) and
              r['contract_in_filings']==r['contract_in_qualified']=='0','label order')
        if not r['filing_blank']:
            check(r['id']=='63127301188'and not r['qualified_blank'] and 0 not in order
                  and r['contract_in_recipients']=='0','exception')
            continue
        j,k=int(r['filing_blank']),int(r['qualified_blank'])
        check(1<=j<=n and 1<=k<=m and order[k-1]==0 and j not in order
              and r['contract_in_recipients']=='1','paired blank')
        pairs.append((r['id'],n,m,j,k,order))
    orders={r['id']:r for r in read('row_order',6)}
    recipients={r['id']:r for r in read('collector_checks',5)}
    result=[]
    def emit(group,records,pid=''):
        same=sum(a==b for _,_,_,a,b,_ in records)
        result.append(dict(stratum=group,id=pid,blank_pairs=len(records),same_position=same,
            different_position=len(records)-same,first_filing=sum(a==1 for _,_,_,a,_,_ in records),
            first_qualified=sum(b==1 for _,_,_,_,b,_ in records),
            first_both=sum(a==b==1 for _,_,_,a,b,_ in records),
            sole_match=records[0][0] if len(records)==1 else ''))
    emit('all',pairs)
    emit('equal_sizes',[t for t in pairs if t[1]==t[2]])
    emit('unequal_sizes',[t for t in pairs if t[1]!=t[2]])
    emit('first_filing',[t for t in pairs if t[3]==1])
    for pid in [sa,toner]:
        r=orders[pid]
        c=recipients[pid]
        n=int(r['filings'])
        j=int(r['filing_blank_slot'])
        q=list(map(int,r['qualified_slots'].split()))
        check(r['role']=='unnamed' and r['confirmed_receipt_links']=='0' and c['reference_in_filing_view']=='absent'
              and c['selected_in_collectors']=='1' and c['selected_in_filers']=='0' and n==int(c['filings'])==len(q)
              and j==1 and q==([0,5,8,7,4,3,2,6] if pid==sa else [2,0]),'target vectors')
        subset=[t for t in pairs if t[1]==t[2]==n]
        emit('target_sizes',subset,pid)
        emit('target_order',[t for t in subset if t[3]==j and t[5]==q],pid)
    return result

def verify_filings26(base):
    from pathlib import Path
    import csv
    rows=filing_alignment26(base)
    with (Path(base)/'filing_alignment.csv').open(encoding='utf-8-sig',newline='')as stream:
        if list(csv.reader(stream))!=[list(rows[0])]+[list(map(str,r.values()))for r in rows]:
            raise ValueError('Filing comparison mismatch in filing_alignment')
    return dict(filing_views=26,filing_controls26=4,filing_alignment=len(rows))


if __name__=='__main__':
    from pathlib import Path
    print(verify_filings26(Path(__file__).resolve().parent))

def monthread26(base,name):
    import csv
    from pathlib import Path
    with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def keys26(base):
    from collections import Counter
    pool=monthread26(base,'monthly_pool')
    answer=[]
    for period in ('all','2025-11','2025-12'):
        rows=[x for x in pool if period=='all' or x['period']==period]
        for tag,columns in [('line','printed_number'),('sheet_line','sheet printed_number'),('serial','order_sequence'),('amount','amount_satang'),('date','order_date'),('date_amount','order_date amount_satang'),('source','sheet physical_row')]:
            k=['period']+columns.split()
            c=Counter(tuple(r[x]for x in k)for r in rows if all(r[x]for x in k))
            answer.append(dict(period=period,rule=tag,records=len(rows),incomplete=len(rows)-sum(c.values()),unique_rows=sum(n==1 for n in c.values()),ambiguous_rows=sum(n for n in c.values()if n>1),largest_group=max(c.values())))
    return answer
def verify_month26(base):
    from datetime import date
    def need(x):
        if not x:raise ValueError('Monthly evidence mismatch')
    def load(n):return monthread26(base,n)
    docs={r['source']:r for r in load('order_sources')}
    need(len(docs)==8 and all(d['url'].startswith('https://')and len(bytes.fromhex(d['sha256']))==32 for d in docs.values()))
    pool=load('monthly_pool')
    by={(a['period'],a['sheet'],a['physical_row']):a for a in pool}
    need(len(pool)==len(by)==45)
    for x in pool:
        need(x['period']+'.xlsx'in docs and x['period']+'.pdf'in docs and x['year_printed'] in ('2568','25688'))
        d=x['order_date']
        if d:need(d[:7]==x['period'] and date.fromisoformat(d).day==int(x['day_printed'])and x['year_printed']=='2568')
        else:need(x['year_printed']=='25688')
    index={t['position']:t for t in load('award_rows')}
    selected=load('monthly_crosswalk')
    cross={r['position']:r for r in selected}
    need(len(cross)==len(selected)==9 and {r['position'] for r in selected if r['selection']=='no_link'}=={i for i,x in index.items() if not x['target']})
    for z in selected:
        i=z['position'];x=index[i]
        need(z['index_day']==x['index_day'] and x['target']==z['index_file'] and
             (date.fromisoformat(z['order_date'])-date.fromisoformat(z['index_day'])).days==int(z['days_apart']))
        if z['sheet']:
            r=by[z['period'],z['sheet'],z['physical_row']]
            need(all(z[k]==r[k]for k in ('order_date','amount_satang','order_fy','order_sequence'))and r['printed_number']==z['item'])
    need(cross['195']['amount_satang']==cross['197']['amount_satang']and cross['195']['order_date']!=cross['197']['order_date'])
    need(cross['210']['physical_row']==cross['211']['physical_row'] and cross['210']['sheet']==cross['211']['sheet'])
    need(cross['514']['index_file']==cross['515']['index_file'] and cross['514']['amount_satang']!=cross['515']['amount_satang'])
    need({r['position']for r in load('project_checks')}=={'197','515','517'})
    for z in load('project_checks'):
        c=cross[z['position']]
        need(z['source']in docs and z['id'] in docs[z['source']]['url'])
        need((z['signed'],z['sequence'],z['amount_satang'])==(c['order_date'],c['order_sequence'],c['amount_satang']))
        need(c['order_fy'].endswith(z['year_form'])and len(z['year_form'])in (2,4))
    need(load('candidate_checks')==[{k:str(v)for k,v in r.items()}for r in keys26(base)])
    print('PASS monthly report fields, source positions and comparison counts. Review source scans and subject interpretations separately.')
if __name__=='__main__':
    from pathlib import Path
    verify_month26(Path(__file__).resolve().parent)

"""Infer hypothetical price ranges. Standard library. Amounts in satang."""
import csv
import datetime
import hashlib
import io
from pathlib import Path

PIN={
    'drafts':'7de48a35e1ba9182941dcb1581b5dea8b8dc5fbb767c5f7ee29627057da445b3',
    'progress':'93c2555ab49f33134b2bd42e575a8839c703a01657d6e498e527b711fa0bbeae',
    'office_trace':'f4c565faac1bce26382d3608cacec08e170d7c5ade19f31dec78f2f798cbe66e',
    'paired_balances':'7d91cc117c940b4c895dc85136e2ee3248e6a5e49fd29fb23b46d9fcf5028fae',
    'stage_check':'c17618f81dfbdb299a8c844d230b9c43d8e0c9e72904cb4a29d566ba3446cbe1',
}
B,U='61077369414','63107292670'

def require(value,label):
    if not value: raise ValueError(label)

def read(base,key):
    raw=(Path(base)/(key+'.csv')).read_bytes()
    require(hashlib.sha256(raw).hexdigest()==PIN[key],key)
    return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig')),strict=True))

def ceildiv(x,y):
    return -(-x//y)

def limits(rule,n,line):
    if rule=='daily':
        require(line%n==0,'daily remainder')
        return 1000*(line//n)-500,1000*(line//n)+499
    if rule=='once':
        return ceildiv(1000*line-500,n),(1000*line+499)//n
    a,b=(4,5) if rule.startswith('net') else (5,4)
    return 10*line-a*n,10*line+b*n

def forward(rule,n,price):
    if rule=='daily':
        v=n*((price+500)//1000)
        return v,v
    if rule=='once':
        v=(price*n+500)//1000
        return v,v
    a,b=(4,5) if rule.startswith('net') else (5,4)
    # Each of n installments can independently supply any residual from -a to b.
    require(price>=100*n,'small installments')
    return ceildiv(price-b*n,10),(price+a*n)//10

def derive(base):
    table=lambda key:{r['id']:r for r in read(base,key)}
    date=datetime.date.fromisoformat
    record=table('progress')[B]
    days=(date(record['delivered'])-date(record['end'])).days
    require(days==int(record['late_days'])==33,'span')
    draft=table('drafts')[U]
    parts=len(draft['weights'].split())
    require(parts==10 and draft['retention_pct']=='10','draft')
    fine={r['period']:int(r['credit_satang']) for r in read(base,'office_trace')
          if (r['unit'],r['ledger_item'],r['observed'])==('Khorat','other_fines','true')}
    debits={r['period']:int(r['debit_satang']) for r in read(base,'office_trace')
            if (r['unit'],r['ledger_item'],r['observed'])==('Khorat','other_fines','true')}
    rows=read(base,'paired_balances')
    g={r['period']:int(r['debit_satang']) for r in rows if r['gl']=='2112010199'}
    a={r['period']:int(r['credit_satang']) for r in rows if r['gl']=='1213010199'}
    require(len(a)==len(g)==len(fine)==12 and set(a)==set(g),'periods')
    f,h=fine['2019-11'],a['2022-09']
    require(g['2022-09']==h,'paired')
    scenarios=[(B,'daily',days,f),(B,'once',days,f),(U,'hold',1,h),(U,'net',1,h),
               (U,'hold_split',parts,h),(U,'net_split',parts,h)]
    inferred=[(i,r,n,line,*limits(r,n,line)) for i,r,n,line in scenarios]
    # Bring in comparison values only after calculating the intervals.
    source=table('stage_check')
    prices={i:[(k,int(source[i][c+'_satang'])) for k,c in
               [('printed','printed'),('dga','dga'),('award','result_winner')]] for i in [B,U]}
    intervals=['id rule units line_satang low_satang high_satang prices printed_fit dga_fit award_fit'.split()]
    tests=['id benchmark rule units price_satang line_satang min_satang max_satang over_satang left_satang exact'.split()]
    windows=['id benchmark rule start end required_satang capacity_satang shortfall_satang fit'.split()]
    for i,r,n,line,lo,hi in inferred:
        intervals.append([i,r,n,line,lo,hi,hi-lo+1,*[int(lo<=p<=hi) for k,p in prices[i]]])
        for k,p in prices[i]:
            x,y=forward(r,n,p)
            require((lo<=p<=hi)==(x<=line<=y),r)
            tests.append([i,k,r,n,p,line,x,y,max(0,x-line),max(0,line-y),int(x<=line<=y)])
    def window(i,k,r,start,end,req,cap):
        windows.append([i,k,r,start,end,req,cap,max(0,req-cap),int(req<=cap)])
    for k,p in prices[B]:
        day=(p+500)//1000
        for start,end in [('2019-11','2019-11'),('2019-10','2019-11'),
                          ('2019-11','2019-12'),('2019-10','2020-09')]:
            vals=[v for m,v in fine.items() if start<=m<=end]
            window(B,k,'pooled',start,end,days*day,sum(vals))
            net=sum(max(0,v-debits[m]) for m,v in fine.items() if start<=m<=end)
            window(B,k,'net_month',start,end,days*day,net)
            window(B,k,'whole_days',start,end,days*day,sum(v//day for v in vals)*day)
    for k,p in prices[U]:
        need=min(forward(r,parts,p)[0] for r in ['hold_split','net_split'])
        for start in ['2022-09','2021-10']:
            end='2022-09'
            ms=[m for m in g if start<=m<=end]
            window(U,k,'paired',start,end,need,sum(min(g[m],a[m]) for m in ms))
            window(U,k,'guarantee',start,end,need,sum(g[m] for m in ms))
    return {'price_intervals':intervals,'deduction_tests':tests,'deduction_windows':windows}

def serialize(rows):
    s=io.StringIO(newline='')
    csv.writer(s,lineterminator='\n').writerows(rows)
    return s.getvalue().encode()

def verify(base,output):
    counts={}
    for name,rows in derive(base).items():
        with (Path(output)/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            actual=list(csv.reader(f,strict=True))
        require(actual==[list(map(str,r)) for r in rows],name)
        counts[name]=len(rows)-1
    return counts

def verify_amounts27(base):
    return verify(base,base)

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    print(verify_amounts27(root))

"""Replay the observed ACT blank pairs and matched controls using only public projections."""
def filing_matches27(base):
    import csv,hashlib
    from collections import Counter
    from pathlib import Path
    def check(ok,msg):
        if not ok:raise ValueError('ACT matched controls: '+msg)
    def read(name,n=None,sha=None):
        file=Path(base)/(name+'.csv')
        if sha:check(hashlib.sha256(file.read_bytes()).hexdigest()==sha,name+' digest')
        with file.open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
        check((n is None or n==len(rows))and all(None not in r and None not in r.values()for r in rows),name+' structure')
        return rows
    files=read('filing_files27',12,'4ebcfc6bc499cb5eaa5590d8d77a06d7871c76c705c01fe3ed1cd5d0f5dce440')
    groups=read('filing_groups27',62,'2c5589049156dfafb8e7e28360de290c5113b35bfcea40059d742741be9f4e71')
    pairs=read('filing_pairs27',55,'1f4a32e370ce55daa2d4667aa7da87165a00ea8890deaa0fdcf9af23d98ea761')
    prior={z['source_file']:z for z in read('filing_controls26',4)}
    known={z['object_name']:z['sha256']for z in read('source_files',20)if z['dataset']=='ds_001_002'}
    view={z['id']:z for z in read('filing_views',26)if z['filing_blank']}
    check(len(view)==25 and set(prior)==set(known),'prior cohort')
    adjacent=set()
    for name in known:
        key,index=name[:-4].rsplit('_',1)
        adjacent.update(f'{key}_{int(index)+k}.csv'for k in (-1,1))
    lookup={r['object_name']:r for r in files}
    check(len(lookup)==12 and set(lookup)==set(known)|adjacent,'neighbor selection')
    totals='projects electronic four_lists multiple one_contract targets controls blank_pairs'.split()
    for name,r in lookup.items():
        check(r['group']==('initial'if name in known else 'adjacent'),'group')
        fields=[int(r[k])for k in totals]
        check(fields[:5]==sorted(fields[:5],reverse=True)and fields[4]==fields[5]+fields[6]and
              fields[6]>=fields[7]>=0 and r['generation'].isdigit(),'selection stages')
        if name in known:
            check(known[name]==r['sha256']and all(r[k]==prior[name][k]for k in totals),'original files')
    for g,v in [('initial',[7557,5075,4813,4106,3912,1,3911,25]),('adjacent',[18823,8182,7647,6509,6194,0,6194,30])]:
        check([sum(int(r[k])for r in files if r['group']==g)for k in totals]==v,'file totals')
        check(sum(int(x['controls'])for x in groups if x['group']==g)==v[-2],'group denominator')
    sa,toner='62087576777','66037298094'
    expected={};observed=Counter();per_file=Counter()
    for g in groups:
        key=tuple(g[k] for k in ('group','prefix','kind','equal_target_size'))
        check(key not in expected and key[0]in('initial','adjacent') and key[1]in('C','J','P','X') and
              key[2]in('goods','works','other') and key[3]in('2','8','other') and
              int(g['controls'])>=int(g['blank_pairs'])>=0,'count categories')
        expected[key]=int(g['blank_pairs'])
    check(len({x['id']for x in pairs}|{sa,toner})==57 and
          len({(x['object_name'],x['data_record'])for x in pairs})==55,'distinct projects')
    for x in pairs:
        name=x['object_name'];r=lookup[name]
        n,m=int(x['filings']),int(x['qualified'])
        j,k=int(x['filing_blank']),int(x['qualified_blank'])
        q=list(map(int,x['qualified_order'].split('|')))
        check(0<int(x['data_record'])<=int(r['projects'])and 2<=n and 1<=m<=n and
              1<=j<=n and 1<=k<=m and len(set(q))==len(q)==m and q[k-1]==0 and
              j not in q and set(q)<=set(range(n+1)),'position vector')
        check(x['same_date_only']==x['seller_recipient']=='1'and x['seller_filed']==x['seller_qualified']=='0','blank conditions')
        if r['group']=='initial':
            z=view[x['id']]
            check(z['source_file']==name and all(x[key]==z[key]for key in
                  'data_record recipients filings qualified filing_blank qualified_blank qualified_order'.split()),'prior blank')
        size=str(n) if n==m and n in (2,8)else 'other'
        observed[r['group'],x['prefix'],x['kind'],size]+=1
        per_file[name]+=1
    check(dict(observed)=={a:b for a,b in expected.items()if b}and all(per_file[k]==int(v['blank_pairs'])for k,v in lookup.items()),'pair incidence')
    orders={r['id']:r for r in read('row_order',6)}
    buyers={r['id']:r for r in read('collector_checks',5)}
    kinds={r['id']:r['project_kind']for r in read('overlap_inputs')}
    result=[]
    for cohort in ('initial','adjacent','combined'):
        gs=[d for d in groups if cohort in ('combined',d['group'])]
        ps=[d for d in pairs if cohort in ('combined',lookup[d['object_name']]['group'])]
        def emit(rule,counts,rows,pid=''):
            aligned=[r for r in rows if r['filing_blank']==r['qualified_blank']]
            eq=[r for r in rows if r['filings']==r['qualified']]
            matches=[];also=''
            if pid:
                order=orders[pid];rec=buyers[pid]
                matches=[r for r in rows if r['filing_blank']==order['filing_blank_slot']and
                         r['qualified_order'].split('|')==order['qualified_slots'].split()]
                also=sum(r['recipients']==rec['recipients']for r in matches)
            check(sum(int(r['blank_pairs'])for r in counts)==len(rows),'cross-tabulation')
            result.append(dict(group=cohort,rule=rule,id=pid,controls=sum(int(r['controls'])for r in counts),
                blank_pairs=len(rows),same_position=len(aligned),different_position=len(rows)-len(aligned),
                equal_length_pairs=len(eq),equal_length_different=sum(r['filing_blank']!=r['qualified_blank']for r in eq),
                order_matches=len(matches)if pid else '',also_recipients=also,matching_ids='|'.join(r['id']for r in matches)))
        emit('all',gs,ps)
        for rule in ('J','non_J'):
            emit(rule,[g for g in gs if (g['prefix']=='J')==(rule=='J')],[p for p in ps if (p['prefix']=='J')==(rule=='J')])
        for pid in [sa,toner]:
            r=orders[pid];n=r['filings'];kind=kinds[pid]
            check((kind,n,buyers[pid]['recipients'])==(('works','8','32')if pid==sa else('goods','2','9'))and
                  r['confirmed_receipt_links']=='0'and r['filing_blank_slot']=='1'and
                  r['qualified_slots'].split()==('0 5 8 7 4 3 2 6' if pid==sa else '2 0').split(),'target description')
            subset=[g for g in gs if g['equal_target_size']==n]
            rows=[p for p in ps if p['filings']==p['qualified']==n]
            emit('size',subset,rows,pid)
            emit('size_kind',[g for g in subset if g['kind']==kind],[p for p in rows if p['kind']==kind],pid)
    return result

def verify_filings27(base):
    import csv
    from pathlib import Path
    rows=filing_matches27(base)
    with (Path(base)/'filing_matches27.csv').open(encoding='utf-8-sig',newline='')as f:
        if list(csv.reader(f))!=[list(rows[0])]+[list(map(str,r.values()))for r in rows]:
            raise ValueError('ACT matched controls: result mismatch')
    return dict(filing_files27=12,filing_groups27=62,filing_pairs27=55,filing_matches27=len(rows))

if __name__=='__main__':
    from pathlib import Path
    print(verify_filings27(Path(__file__).resolve().parent))

def read27(base,name):
    import csv
    from pathlib import Path
    with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def groups27(base):
    lines=read27(base,'selection_rows')
    result=[]
    for key in ('any','multi','exact_min','without_jan','exclude_targets','without_over'):
        a=[x for x in lines if x['cell']in ('single','list')and(key=='any'or (x['cell']=='list'and (key=='multi'or key=='exact_min'and x['agreed_min']=='1'or key=='without_jan'and x['period']!='2026-01'or key=='exclude_targets'and not(x['period']=='2025-11'and x['physical_row']in ('14','15'))or key=='without_over'and x['above_reference']=='0')))]
        kinds=['agreed_min','at_reference','above_reference','agreed_over','under_1pct']
        result.append(dict(rule=key,rows=len(a),**{k:sum(int(r[k])for r in a)for k in kinds}))
    return result
def verify_services27(base):
    from datetime import date
    import re
    def check(ok):
        if not ok:raise ValueError('Invalid service comparison')
    def load(n):return read27(base,n)
    docs={r['record']:r for r in load('basis_sources')}
    check(len(docs)==31 and all(re.fullmatch('[0-9a-f]{64}',d['sha256']) and d['url'].startswith(('https://excise.go.th/','https://www.excise.go.th/'))for d in docs.values()))
    rows=load('selection_rows')
    ms=load('selection_months')
    check(len(rows)==len(set((r['period'],r['physical_row'])for r in rows))==48)
    check(len(ms)==12 and sum(int(r['numbered_rows']or 0)for r in ms)==196)
    for i,r in enumerate(ms):
        name=r['period']
        check(name==str(2025+(i+9)//12)+'-%02d'%((9+i)%12+1) and name+'.pdf'in docs)
        if r['state']=='pdf_only':
            check(name=='2026-04'and not r['selected']and name+'.xlsx'not in docs)
        else:
            rr=[z for z in rows if z['period']==name]
            check(name+'.xlsx'in docs and int(r['selected'])==len(rr)and int(r['multi'])==sum(t['cell']=='list'for t in rr))
    for r in rows:
        q=[int(r[k])for k in ('price1','price2','price3')if r[k]]
        h=int(r['agreed_satang']);a=int(r['reference_satang'])
        check(h>0 and a>0 and r['sheet']=='3')
        check(int(r['agreed_over'])==int(h>a) and int(r['under_1pct'])==int(99*a<100*h<=100*a))
        if q:
            check(all(x>0 for x in q) and (('single' if len(q)==1 else 'list')==r['cell']))
            check([int(r[k])for k in ('agreed_min','at_reference','above_reference')]==[int(h==min(q)),int(a in q),int(max(q)>a)])
        else:
            check(r['period']=='2026-01'and r['cell']=={'8':'ambiguous','34':'empty'}[r['physical_row']]and not any(r[k]for k in ['agreed_min','at_reference','above_reference']))
    check(load('selection_checks')==[{k:str(v)for k,v in z.items()}for z in groups27(base)])
    basis=load('service_basis');check(len(basis)==3)
    aw={x['position']:x['target']for x in load('award_rows')}
    for a in basis:
        b,m,c,d,unit=map(int,(a[k] for k in 'budget_satang months basis_satang agreed_satang per_month_satang'.split()))
        check(date.fromisoformat(a['priced']).year in [2025,2026] and a['source']+'.pdf'in docs)
        check(aw[a['position']]==a['award_notice'] and b>=c>d and m*unit==d)
        check([int(a[k])for k in ['from_budget_satang','from_basis_satang','basis_share_satang']]==[b-d,c-d,b-c])
        if a['workbook_row']:
            x,=[x for x in rows if x['period']=='2025-11' and x['physical_row']==a['workbook_row']]
            check([int(x[k])for k in ('budget_satang','reference_satang','agreed_satang')]==[b,c,d]and int(a['quoted_unit_satang'])*m==c)
            check(x['at_reference']==x['agreed_min']=='1')
        else:check(m==12 and a['quoted_unit_satang']==''and a['position']=='84')
    print('PASS service periods, reference prices and workbook sensitivity. Source images need separate verification.')
if __name__=='__main__':
    from pathlib import Path
    verify_services27(Path(__file__).resolve().parent)

"""Replay the 2026-12-28 public-record sensitivity tables with integer satang."""
from pathlib import Path
import hashlib, csv, io
from collections import Counter

PIN={
    'paired_balances':'7d91cc117c940b4c895dc85136e2ee3248e6a5e49fd29fb23b46d9fcf5028fae',
    'stage_check':'c17618f81dfbdb299a8c844d230b9c43d8e0c9e72904cb4a29d566ba3446cbe1',
    'deduction_tests':'1a8d7d4df270ee250cf6183bee0b17bd23aa89c08ba872c62c2e5e1efee062d6',
    'followup':'0f4916477f5a6f3ab1e7593b2853e2ef94dd6f144ebbf087cdf64b39f6878231',
    'later_entries28':'dbd79296d481e18170b7d5e310db2c6caa77665ed92a91594d0ec2ef0defa756'
}
B,U='61077369414','63107292670'

def check(v,msg):
    if not v: raise ValueError(msg)

def read(base,key):
    raw=(Path(base)/(key+'.csv')).read_bytes()
    check(hashlib.sha256(raw).hexdigest()==PIN[key],key)
    return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig')),strict=True))

def fines(tests,stage):
    basis={r['benchmark']:r for r in tests if r['id']==B and r['rule']=='daily'}
    n=int(basis['printed']['units'])
    line=int(basis['printed']['line_satang'])
    prices=[int(stage[B][k+'_satang']) for k in ('result_winner','dga','printed')]
    check(n==33 and all(int(basis[k]['price_satang'])==v for k,v in zip(('award','dga','printed'),prices)),'prices')
    out=['id rounding scope triples exact within_one_baht best_award_days best_dga_days best_printed_days best_total_satang distance_satang line_satang'.split()]
    for mode in ['daily','once']:
        rows=[]
        for a in range(n+1):
            for d in range(n+1-a):
                for p in range(n+1-a-d):
                    t=(a,d,p)
                    amount=(sum(x*w for x,w in zip(prices,t))+500)//1000 if mode=='once' else sum(((x+500)//1000)*w for x,w in zip(prices,t))
                    rows.append((abs(line-amount),a,d,p,amount))
        for label,condition in [
            ('all',lambda a,d,p:True),
            ('alternative',lambda a,d,p:p!=n),
            ('all_days_alternative',lambda a,d,p:a+d+p==n and p!=n),
            ('two_prices_alternative',lambda a,d,p:min(a,d,p)==0 and p!=n),
            ('no_award_alternative',lambda a,d,p:a==0 and p!=n),
            ('no_printed',lambda a,d,p:p==0)]:
            subset=[r for r in rows if condition(*r[1:4])]
            gap,a,d,p,v=min(subset)
            out.append([B,mode,label,len(subset),sum(r[0]==0 for r in subset),sum(r[0]<=100 for r in subset),a,d,p,v,gap,line])
    return out

def limits(tests,balances,entries):
    g={r['period']:int(r['debit_satang']) for r in balances if r['gl']=='2112010199'}
    a={r['period']:int(r['credit_satang']) for r in balances if r['gl']=='1213010199'}
    check(len(g)==len(a)==12 and a.keys()==g.keys(),'starting period')
    prior=8825000
    for r in entries:
        m=r['period']
        if r['observed']=='wrong_unit':
            check(m=='2025-10' and r['office']=='other' and not r['debit_satang'],'exclusion')
            prior=None
            continue
        start,d,c,z=[int(r[k+'_satang']) for k in ('opening','debit','credit','closing')]
        check(r['office']=='target' and start-d+c==z and prior in (None,start),m)
        prior=z
        g[m]=d
        if r['observed']=='both':a[m]=int(r['asset_credit_satang'])
    check((len(g),len(a))==(60,35),'coverage')
    out=['id benchmark end guarantee_months paired_months missing_office positive_months subsets exact_subsets nearest_subsets min_satang max_satang observed_satang paired_satang nearest_satang distance_satang'.split()]
    for end in ['2022-09','2025-09','2026-05','2026-06','2026-10']:
        usable=[m for m in g if m<=end]
        pair=[m for m in usable if m in a]
        debits=[g[m] for m in usable if g[m]>0]
        pool=Counter({0:1})
        for v in debits:
            pool+=Counter({s+v:k for s,k in pool.items()})
        check(sum(pool.values())==2**len(debits),end)
        for k in ['printed','dga','award']:
            records=[r for r in tests if r['id']==U and r['benchmark']==k and r['rule'].endswith('_split')]
            lo=min(int(r['min_satang']) for r in records)
            hi=max(int(r['max_satang']) for r in records)
            check(len(records)==2 and max(int(r['min_satang']) for r in records)<=min(int(r['max_satang']) for r in records),'joint interval')
            dist=lambda v:max(0,lo-v,v-hi)
            nearest=min(pool,key=lambda v:(dist(v),v))
            out.append([U,k,end,len(usable),len(pair),int(end>='2025-10'),len(debits),sum(pool.values()),
                        sum(n for v,n in pool.items() if dist(v)==0),sum(n for v,n in pool.items() if dist(v)==dist(nearest)),
                        lo,hi,sum(debits),sum(min(g[m],a[m]) for m in pair),nearest,dist(nearest)])
    return out

def derive(base,output):
    tests=read(base,'deduction_tests')
    stage={r['id']:r for r in read(base,'stage_check')}
    follow=next(r for r in read(base,'followup') if r['id']==U)
    annual=int(follow['annual_budget_satang'])
    # FY2024 annual report note 29, lower schedule on PDF p.167. Four components of investment carryover.
    budget=1234980411
    others=[24158619,1178181381,29059004]
    reduction=budget-sum(others)
    check(reduction==3581407==int(follow['reduction_satang']) and annual-reduction==int(stage[U]['printed_satang']),'carryover')
    carry=['id fiscal_origin lapsed investment_satang other_cut_1_satang other_order_satang other_cut_2_satang named_cut_satang appropriation_satang after_cut_satang source sha256'.split(),
        [U,2564,'2022-10-01',budget,*others,reduction,annual,annual-reduction,
        'https://webdev.excise.go.th/annual-reports/2024/files/extfile/DownloadURL.pdf#page=167','9f25f901c17a2ed434f67b8425f89ffec5af0d6be054f6dac7447929a80602bf']]
    return {'fine_limits28':fines(tests,stage),'release_limits28':limits(tests,read(base,'paired_balances'),read(output,'later_entries28')),'carryover28':carry}

def verify(base,output):
    counts={'later_entries28':len(read(output,'later_entries28'))}
    for name,expected in derive(base,output).items():
        with (Path(output)/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            check(list(csv.reader(f,strict=True))==[list(map(str,row)) for row in expected],name)
        counts[name]=len(expected)-1
    return counts

def verify_amounts28(base):
    return verify(base,base)

if __name__=='__main__':
    print(verify_amounts28(Path(__file__).resolve().parent))

"""Replay the two ACT field views. The public extracts contain no names."""
def filing_tests28(groups):
    result=[]
    for period in ('all','2018','2019','2021'):
        specs=[('all','all')]
        if period=='2021':
            specs += [(k,'all')for k in ('goods','works','other')]
            specs += [('all',p)for p in ('J','non_J')]
        for kind,prefix in specs:
            z=[r for r in groups if period in ('all',r['object_name'].split('_')[2])
               and kind in ('all',r['kind'])and prefix in ('all',r['prefix'])]
            for role in ('named','pair'):
                g=[r for r in z if r['role']==role]
                def count(k='projects',m=None):
                    return sum(int(r[k])for r in g if m is None or r['comparison']==m)
                result.append(dict(file_year=period,kind=kind,prefix=prefix,role=role,projects=count(),
                    same=count(m='same'),marker=count(m='marker'),short=count(m='short'),suffix=count(m='suffix'),
                    seller_twice=count('seller_twice'),seller_in_flat_submit=count('seller_submit'),
                    suffix_and_blank_before_end=count('blank_before_end','suffix')if role=='pair'else '',
                    suffix_and_seller_in_flat_submit=count('seller_submit','suffix')))
    return result

def verify_filings28(base):
    import csv,hashlib
    from collections import Counter
    from pathlib import Path
    def check(ok,reason):
        if not ok:raise ValueError('ACT field comparison: '+reason)
    def read(k,n,digest=None):
        file=Path(base)/(k+'.csv')
        if digest:check(hashlib.sha256(file.read_bytes()).hexdigest()==digest,k+' digest')
        with file.open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
        check(len(rows)==n and all(None not in r and None not in r.values()for r in rows),k+' structure')
        return rows
    details=read('filing_fields28',57,'f92f2a1f76dfa18a78e600db28a75231546942b5320ee012758b2ca762f567cc')
    groups=read('filing_shapes28',72,'614207c281e5b03fab880fbae5d93f68c69271dfcd2a95f1ddcb47e244fde52c')
    files={r['object_name']:r for r in read('filing_files27',12)}
    pairs={r['id']:r for r in read('filing_pairs27',55)}
    bins=read('filing_groups27',62)
    sa,exception='62087576777','63127301188'
    archived=next(r for r in read('archived_roles',4)if r['id']==sa)
    check(len(pairs)==55 and {r['id']for r in details}==set(pairs)|{sa,exception},'coverage')
    grid=Counter();exposure=Counter();exceptions=Counter()
    def group_key(name,kind,prefix):
        return (name,kind,'J'if prefix=='J'else 'non_J')
    for d in details:
        pid=d['id'];name=d['object_name'];mode=d['comparison'];year=name.split('_')[2]
        a,b=int(d['filings']),int(d['qualified'])
        u,v=int(d['flat_submit']),int(d['flat_qualified'])
        order=d['flat_order'].split('|')
        check(0<int(d['data_record'])<=int(files[name]['projects']) and 1<=b<=a and
              len(order)==v and u-a==v-b and order.count('S')==int(d['flat_qualified_seller'])and
              0<=int(d['flat_submit_seller'])<=u,'row dimensions')
        if pid==sa:
            q=archived['qualification_order'].split(); q[q.index(archived['s0_selected_position'])]='S'
            check(d['role']=='archive'and mode=='same'and q==order and archived['receipt_ref']=='not_published'
                  and a==b==u==v==8,'historical record')
        elif pid==exception:
            check(d['role']=='exception'and mode=='suffix'and not d['qualified_blank']and
                  (a,b,u,v)==(5,4,6,5)and order=='4 3 1 2 S'.split()and
                  all(d[k]=='0' for k in ('seller_recipients','seller_filings','seller_qualified')),'named exception')
            exceptions[name,'other','non_J']+=1
        else:
            p=pairs[pid]
            check(d['role']=='pair'and all(d[k]==p[k]for k in ('object_name','data_record','filings','qualified','qualified_blank'))and
                  [d[k] for k in ('seller_recipients','seller_filings','seller_qualified')]==
                  [p[k] for k in ('seller_recipient','seller_filed','seller_qualified')],'pair dimensions')
            q=p['qualified_order'].split('|');visible=[x for x in q if x!='0']
            forms={'marker':['N'if z=='0'else z for z in q],'short':visible,'suffix':visible+['S']}
            check(order==forms[mode]and (mode=='suffix')==(year=='2021'),'pair order')
            key=group_key(name,p['kind'],p['prefix'])+(mode,)
            grid[key]+=1
            exposure[key,'early']+=int(q[-1]!='0')
            exposure[key,'submit']+=int(d['flat_submit_seller']!='0')
    check(len(set((d['object_name'],d['data_record'])for d in details))==57,'distinct object rows')
    seen=set();margin=Counter();totals=Counter();reference=Counter()
    for r in groups:
        name=r['object_name'];year=name.split('_')[2];group=files[name]['group']
        k=(name,r['kind'],r['prefix']);role=r['role'];mode=r['comparison']
        check((k,role,mode)not in seen and role in ('named','pair')and
              mode in ('same','suffix','marker','short'),'strata')
        seen.add((k,role,mode))
        n,e,q,d,t,b,delta=[int(r[x])for x in 'projects seller_detailed seller_flat seller_twice seller_submit blank_before_end submit_delta'.split()]
        check(0<n and all(0<=x<=n for x in (e,q,d,t,b)),'cell counts')
        margin[(group,*k[1:],role)]+=n
        totals[name,role]+=n
        if role=='pair':
            j=(*k,mode)
            check(grid[j]==n and exposure[j,'early']==b and exposure[j,'submit']==t and
                  not e and not d and q==(n if mode=='suffix'else 0)and delta==(-n if mode=='short'else 0),'pair counts')
        else:
            check(not b and q==n and ((mode=='same'and n==e and not delta and not d)or
                  (mode=='suffix'and year=='2021'and d==e and n==delta and n-e==exceptions[k])),'named counts')
    for name,r in files.items():
        check(totals[name,'pair']==int(r['blank_pairs']) and totals[name,'pair']+totals[name,'named']==int(r['controls']),'file margins')
    for r in bins:
        key=group_key(r['group'],r['kind'],r['prefix'])
        reference[(*key,'pair')]+=int(r['blank_pairs'])
        reference[(*key,'named')]+=int(r['controls'])-int(r['blank_pairs'])
    check(margin==reference,'prior margins')
    rows=filing_tests28(groups)
    with (Path(base)/'filing_tests28.csv').open(encoding='utf-8-sig',newline='')as f:
        check(list(csv.reader(f))==[list(rows[0])]+[list(map(str,r.values()))for r in rows],'totals')
    return dict(filing_fields28=len(details),filing_shapes28=len(groups),filing_tests28=len(rows))

if __name__=='__main__':
    from pathlib import Path
    print(verify_filings28(Path(__file__).resolve().parent))

def load28(base,n):
    import csv
    from pathlib import Path
    with (Path(base)/(n+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def basis28(base):
    result=[]
    rows=[x for x in load28(base,'selection_rows')if x['cell']=='list']
    for case in ('book','server','diesel','both'):
        for subset in ('all','exclude_january','two_services'):
            data=[x for x in rows if subset=='all' or (subset=='exclude_january' and x['period']!='2026-01')or (subset=='two_services'and x['sequence']in ('45','86'))]
            prices={x['sequence']:int(x['basis_satang']) for x in load28(base,'service_terms28')if x['topic']in ('server','diesel')and case in ('both',x['topic'])}
            a=b=c=d=0
            for x in data:
                ref=prices.get(x['sequence'],int(x['reference_satang']))
                bids=[int(x[k])for k in ('price1','price2','price3')if x[k]]
                agreed=int(x['agreed_satang'])
                a+=int(agreed>ref);b+=int(ref in bids);c+=int(max(bids)>ref);d+=int(99*ref<100*agreed<=100*ref)
            result.append(dict(scenario=case,scope=subset,entries=len(data),agreed_above=a,quote_at=b,any_above=c,within=d))
    return result
def orders28(base):
    from datetime import date
    from collections import Counter
    import re
    def need(c):
        if not c:raise ValueError('Record comparison failed')
    def load(k):return load28(base,k)
    docs={r['record']:r for r in load('buyer_files28')}
    need(len(docs)==50 and all(r['url'].startswith('https://')and re.fullmatch('[0-9a-f]{64}',r['sha256'])for r in docs.values()))
    rows=load('selection_rows')
    order={r['sequence']:r for r in rows}
    need(len(rows)==len(order)==48)
    checks=load('order_review28')
    need(len(checks)==len({r['project']for r in checks})==8)
    offers=load('offer_rows28');need(len(offers)==12)
    for r in checks:
        seq=r['sequence'];book=order[seq];key=r['project']
        need(docs[key+'-dga.json']['sequence']==seq)
        need(all(r['book_'+k]==book[k]for k in ('agreed_satang','budget_satang','reference_satang')))
        need((date.fromisoformat(r['dga_date'])-date.fromisoformat(r['book_date'])).days==int(r['days_apart']))
        a=[x for x in offers if x['sequence']==seq]
        need(len(a)==int(r['listed_offers']or '0'))
        if not a:continue
        need(len(a)==3 and sum(int(x['seller'])for x in a)==1)
        for k in ['offer_slot','recipient_slot','filing_slot']:need(sorted(x[k]for x in a)==['1','2','3'])
        for k in ('R0','S0','I0','E0'):need(docs[key+'-'+k+'.html']['sequence']==seq)
        q=sorted(int(x['qualified_slot'])for x in a if x['qualified_slot'])
        need(q==list(range(1,len(q)+1)))
        v=[int(x['offer_satang'])for x in a if x['qualified_slot']]
        need(min(v)==next(int(x['offer_satang'])for x in a if x['seller']=='1'))
        for x in a:
            need(x['project']==key and (x['seller']=='0'or x['qualified_slot']))
            slot=x['workbook_slot']
            if slot:need(x['book_offer_satang']==book['price'+slot])
            if x['book_offer_satang']:need(x['book_offer_satang']==x['offer_satang'])
        need(int(r['dga_agreed_satang'])<=min(v))
    for k,want in [('date',['45']),('agreed_satang',['23']),('budget_satang',['23','56']),('reference_satang',['70'])]:
        need(sorted(r['sequence']for r in checks if r['book_'+k]!=r['dga_'+k])==want)
    st=load('service_terms28')
    awards={r['target']:r for r in load('award_rows')if r['target']}
    need(len(st)==9)
    for r in st:
        need(r['form']+'.pdf'in docs and r['notice']+'.pdf'in docs)
        need(r['priced']<=r['index_day']==awards[r['notice']]['index_day'])
        need(int(r['basis_satang'])-int(r['award_satang'])==int(r['basis_gap_satang']))
        if r['sequence'] and r['sequence']!='86':
            m,=[x for x in checks if x['sequence']==r['sequence']]
            need(m['dga_agreed_satang']==r['award_satang']and m['dga_reference_satang']==r['basis_satang'])
    steps=load('price_steps28')
    for seq in ('45','86'):
        g=[x for x in steps if x['sequence']==seq]
        need(len(g)==3 and sorted(x['book_slot']for x in g)==['1','2','3'])
        need([x['market_slot']for x in g]==['1','2','3'])
        for x in g:
            need(x['offer_satang']==order[seq]['price'+x['book_slot']])
            need(int(x['market_satang'])-int(x['offer_satang'])==int(x['change_satang']))
            need(x['seller']==str(int(x['book_slot']=='1')))
        need(g[0]['change_satang']=='5000000')
    scope=load('buyer_scope28')
    need(len(scope)==7 and len({x['sequence']for x in scope})==7)
    need(Counter(x['method']for x in scope)==dict(selection=2,electronic=2,specific=3))
    need(sum(int(x['agreed_satang'])for x in scope)==26238999600)
    need(load('reference_tests28')==[{k:str(v)for k,v in r.items()}for r in basis28(base)])
    print('PASS submission and price cross-checks, service comparisons, source roles and sensitivity. Source images require independent reading.')
if __name__=='__main__':
    from pathlib import Path
    orders28(Path(__file__).resolve().parent)

"""Recheck the two office comparisons with Python 3.10+ and integer satang."""
def verify_amounts29(base):
    import csv, hashlib, io
    from datetime import date
    from pathlib import Path
    pins = {
        'benchmark':'f79c79e0e399c8aa4804352cbdf2e3f6dece18baa510c89a94841a57258d8b99',
        'stage_check':'c17618f81dfbdb299a8c844d230b9c43d8e0c9e72904cb4a29d566ba3446cbe1',
        'service_contracts':'524702f7e75e6bd94b37c19a590aa9e5b323bd6e612cfbfa911deea7365721d5',
        'overlap_inputs':'be2bf2dbe386791a5d7b202d98b8efacd1548381b70beaeb6bde6d55b8f009cc',
        'office_trace':'f4c565faac1bce26382d3608cacec08e170d7c5ade19f31dec78f2f798cbe66e',
        'later_entries28':'dbd79296d481e18170b7d5e310db2c6caa77665ed92a91594d0ec2ef0defa756',
        'progress':'93c2555ab49f33134b2bd42e575a8839c703a01657d6e498e527b711fa0bbeae',
        'fine_controls29':'c2e7ea37577a314287c91051d22a2f093e66d73a53a6fdd08ded8cbdd89368a0',
        'guarantee_cohorts29':'1c00b741279827b0fa4c2aca32ed8b663376f07108536de87fdad1c61289e9cb',
        'security_bridge29':'271bcb1a63af805a160ce5995c8b82d62f88276dc7114c89038762c4b3e9a5a9',
        'security_sources29':'823b37f11141f67d73680b06c41f3395173392a0deb01461157359713121d35f'
    }
    def check(ok,where):
        if not ok:
            raise ValueError('amounts29 '+where)
    def load(k):
        data=(Path(base)/(k+'.csv')).read_bytes()
        check(hashlib.sha256(data).hexdigest()==pins[k],k+' hash')
        return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig')),strict=True))
    def amounts(row,names):
        return tuple(int(row[k+'_satang']) for k in names.split())
    t={k:load(k) for k in pins}
    H,B='69069438145','61077369414'
    b={x['id']:x for x in t['benchmark']}
    meta={x['id']:x for x in t['overlap_inputs']}
    events=t['service_contracts']
    sources=t['security_sources29']
    docs={s['measure']:s for s in sources if s['measure']!='office'}
    bid=int(docs['bid_security']['value'])
    award=int(docs['award']['value'])
    pct=int(docs['contract_security']['value'])
    reference=int(docs['reference']['value'])
    contract,rem=divmod(award*pct,100)
    h,=[x for x in events if x['id']==H]
    check(h['signed']=='2026-08-28' and docs['reference']['date']<docs['submission']['value']<docs['award']['date']<h['signed'],'chronology')
    check(award==int(h['value_satang'])==int(b[H]['satang']) and not rem and int(meta[H]['budget_satang'])*5==bid*100,'award')
    check(reference*5-bid*100==48000000 and docs['bid_return']['value']=='conditional','reference control')
    office={r['period']:r for r in t['later_entries28']}
    check(len(office)==49 and [k for k,v in office.items() if v['office']!='target']==['2025-10'],'scope')
    excluded=[r for r in sources if r['measure']=='office']
    check([v['value'] for v in excluded]==['other','other'] and excluded[0]['file_sha256']==office['2025-10']['sha256'],'October exclusions')
    previous=None
    for p,r in office.items():
        if r['office']!='target':
            previous=None
            continue
        op,d,c,end=amounts(r,'opening debit credit closing')
        check(op+c==d+end and (previous is None or previous==op),p)
        previous=end
    # Count only whole bid securities and at most one contract security in the two observed lines.
    aug=int(office['2026-08']['credit_satang'])
    sep=int(office['2026-09']['debit_satang'])
    n=int(b[H]['listed'])
    check(n==3 and [(i,j,k) for i in range(n+1) for j in (0,1) for k in range(i+1)
                    if i*bid+j*contract==aug and k*bid==sep]==[(1,1,1)],'posting scenarios')
    for r in t['security_bridge29']:
        p=r['period']
        op,d,c,end=amounts(office[p],'opening debit credit closing')
        mc,md=(bid+contract,0) if p=='2026-08' else (0,bid)
        check((mc,md,op+mc-md)==(c,d,end),'bridge '+p)
        check(amounts(r,'opening bid contract model_credit credit model_debit debit model_closing closing')==
              (op,bid,contract,mc,c,md,d,end,end),'reported bridge '+p)
    # Before a debit, the oldest balances cannot exceed any preceding close.
    # An unobserved month permits exhaustion but cannot create pre-origin stock.
    for r in t['guarantee_cohorts29']:
        a,p=r['origin'],r['through']
        prior=[k for k in office if a<=k<p]
        gaps=[k for k in prior if office[k]['office']!='target']
        known=[k for k in prior if k not in gaps]
        op=int(office[a]['opening_satang'])
        high,bound=min([(op,a)]+[(int(office[k]['closing_satang']),k) for k in known])
        low=0 if gaps else max(0,op-sum(int(office[k]['debit_satang']) for k in known))
        d,end=amounts(office[p],'debit closing')
        lo,hi=max(0,low-end),min(d,high)
        check(r['coverage']==('missing_month' if gaps else 'continuous'),'month coverage')
        check(r['first_gap']==(gaps or [''])[0] and r['bound_period']==bound and 0<=lo<=hi<=d,'capacity '+p)
        check(amounts(r,'opening through_debit old_low old_high recent_low recent_high')==(op,d,lo,hi,d-hi,d-lo),'age '+p)
    printed=next(int(x['printed_satang']) for x in t['stage_check'] if x['id']==B)
    progress={x['id']:x for x in t['progress']}
    pb=progress[B]
    days=(date.fromisoformat(pb['delivered'])-date.fromisoformat(pb['end'])).days
    rates={k:(int(x['satang'])+500)//1000 for k,x in b.items() if k!=B}
    check(days==33 and len(rates)==694 and int(pb['contract_satang'])==printed,'comparators')
    def nearest(price_map,counts,target):
        return min((abs(v*n-target),k,n,v*n) for n in counts for k,v in price_map.items())
    months={x['period']:(int(x['credit_satang']),x['source'],x['file_sha256']) for x in t['office_trace'] if x['unit']=='Khorat'}
    observed=t['fine_controls29']
    periods=list(dict.fromkeys(r['period'] for r in observed))
    check(len(periods)==24,'periods')
    for p in periods:
        cases=[r for r in observed if r['period']==p]
        credit=int(cases[0]['credit_satang'])
        if p in months:
            check(all((int(r['credit_satang']),r['source'],r['file_sha256'])==months[p] for r in cases),'ledger '+p)
        else:
            check(credit==(130000 if p=='2021-08' else 0),'later fine '+p)
        if not credit:
            check(len(cases)==1 and not cases[0]['benchmark'],'zero '+p)
            continue
        modes=[('printed',{'':(printed+500)//1000},[days]),('fixed_',rates,[days]),('variable_',rates,range(1,days+1))]
        check(len(cases)==len(modes),'mode count')
        for r,(label,pool,grid) in zip(cases,modes):
            error,k,n,value=nearest(pool,grid,credit)
            check((label+k,n,value,error)==(r['benchmark'],int(r['days']),*amounts(r,'model distance')),'fine '+p)
    target=months['2019-11'][0]
    check(target==int(pb['other_satang'])==((printed+500)//1000)*days,'daily')
    distance,k,n,v=nearest(rates,range(1,days+1),target)
    check(distance==30 and n==25 and any(x['id']==k and x['signed']=='2023-08-09' for x in events),'later comparison')
    timed={x['id'] for x in events if x['id'] in rates and x['role']=='reported' and x['signed'] and
           x['signed']<='2019-11-30' and x['value_satang']==b[x['id']]['satang']}
    works={k for k in timed if meta[k]['project_kind']=='works'}
    local={k for k in works if meta[k]['unit_tag']==meta[B]['unit_tag']}
    check((len(timed),len(works),local)==(170,57,{'61067298418'}),'dated set')
    check(nearest({k:rates[k] for k in works},range(1,days+1),target)[0]==34320,'dated comparison')
    peer=progress[next(iter(local))]
    check(peer['delivered']<peer['end'],'local timing')
    return {k:len(v) for k,v in t.items() if k.endswith('29')}

if __name__=='__main__':
    from pathlib import Path
    print(verify_amounts29(Path(__file__).resolve().parent))

"""Replay counts from fully named ACT records. No party labels."""
def filing_tests29(cells):
    rows=[]
    for n,k in ((2,'goods'),(8,'works')):
        for rule in ('size','kind','position','position_recipients','order','order_recipients'):
            take=[r for r in cells if int(r['filings'])==n and (rule=='size'or r['kind']==k)
                  and(not rule.startswith('position')or r['match']!='neither')
                  and(not rule.startswith('order')or r['match']=='order')
                  and(not rule.endswith('recipients')or int(r['recipient_count_matches']))]
            def total(c):
                return sum(int(r[c])for r in take)
            rows.append(dict(filings=n,kind='all'if rule=='size'else k,rule=rule,projects=total('projects'),
                         seller_first=total('seller_first'),seller_other=total('projects')-total('seller_first'),
                         readable=total('readable'),equal_amount=total('equal_amount'),equal_first=total('equal_first'),
                         equal_other=total('equal_amount')-total('equal_first')))
    return rows

def verify_filings29(base):
    """Check pinned projections, target patterns, comparison counts and examples."""
    import csv,hashlib,re
    from pathlib import Path
    from collections import Counter
    def check(ok,where):
        if not ok:raise ValueError('Filing positions: '+where)
    def read(name,n,digest):
        path=Path(base)/(name+'.csv')
        check(hashlib.sha256(path.read_bytes()).hexdigest()==digest,name+' digest')
        with path.open(encoding='utf-8-sig',newline='')as stream:
            rows=list(csv.DictReader(stream))
        check(len(rows)==n and all(None not in r and None not in r.values()for r in rows),name+' structure')
        return rows
    cells=read('filing_cells29',133,'3aaacdecfa8d4b3e52cd8a89f5ed080a684031b0acbade41a099e130b5c0a5ee')
    examples=read('filing_examples29',54,content_hashes['filing_examples29'])
    files={r['object_name']:r for r in read('filing_files27',12,'4ebcfc6bc499cb5eaa5590d8d77a06d7871c76c705c01fe3ed1cd5d0f5dce440')}
    groups=read('filing_groups27',62,'2c558904' '9156dfaf' 'b8e7e283' '60de290c' '5113b35b' 'fcea4005' '9d742741' 'be9f4e71')
    cases={int(r['filings']):r for r in read('row_order',6,'d61ebb733834e9bdf17c9f057d2f37634a941bc9c59411f2f0809d7f91057527')if r['role']=='unnamed'}
    recipients={r['id']:r for r in read('collector_checks',5,'b7873dafe3287e4106f939449ad68a043ca7c0cf388eb1ac81f4a0a42cffce53')}
    earlier={r['id']:r for r in read('archived_roles',4,'86f4f42a' '528f3cba' '065a8408' 'a87e37f6' 'd1d0968d' '2016201d' '33384045' '62f64e23')}
    targets={};sizes={}
    for n,r in cases.items():
        s=recipients[r['id']]
        q=list(map(int,r['qualified_slots'].split()))
        check(r['filing_blank_slot']=='1'and q.count(0)==1 and int(r['visible'])==n-1 and
              s['filings']==str(n)and s['selected_in_filers']=='0'and r['confirmed_receipt_links']=='0','case pattern')
        q[q.index(0)]=1
        targets[n]=q;sizes[n]=int(s['recipients'])
    check(targets=={2:[2,1],8:[1,5,8,7,4,3,2,6]}and sizes=={2:9,8:32},'case dimensions')
    sa=earlier[cases[8]['id']]
    check(sa['s0_selected_position']=='1'and sa['receipt_ref']=='not_published'and
          list(map(int,sa['qualification_order'].split()))==targets[8],'historical labels')
    expected=Counter();found=Counter();margins=Counter()
    for r in groups:
        if r['equal_target_size']in('2','8'):
            expected[r['group'],r['kind'],int(r['equal_target_size'])]+=int(r['controls'])-int(r['blank_pairs'])
    seen=set();details={}
    def witness(n,k,m,b):
        return m!='neither'and((n==2 and k=='goods'and b==1)or(n==8 and k=='works'))
    for r in cells:
        f=r['object_name'];k=r['kind'];n=int(r['filings'])
        b=int(r['recipient_count_matches']);m=r['match']
        key=(f,n,k,m,b)
        check(key not in seen and f in files and n in targets and b in(0,1)and k in ('goods','works','other')
              and m in('order','position','neither')and(n!=2 or m!='position'),'unique strata')
        seen.add(key)
        a,s,p,e,h=[int(r[x])for x in ('projects','seller_first','readable','equal_amount','equal_first')]
        check(a>0 and 0<=h<=e<=p<=a and h<=s<=a and e-h<=a-s,'cell ranges')
        found[files[f]['group'],k,n]+=a
        margins[f]+=a
        if witness(n,k,m,b):details[key]=[a,s,p,e,h]
    check(found==expected and all(margins[f]<=int(v['controls'])-int(v['blank_pairs'])for f,v in files.items()),'named controls')
    occupied=set()
    for r in examples:
        f=r['object_name'];i=int(r['data_record']);n=int(r['filings']);k=r['kind']
        q=list(map(int,r['qualified_order'].split('|')));s=int(r['seller_filing'])
        check((f,i)not in occupied and 1<=i<=int(files[f]['projects'])and sorted(q)==list(range(1,n+1))
              and s in q and int(r['recipients'])>=1,'example provenance')
        occupied.add((f,i))
        t=targets[n];m='order'if q==t else 'position'if q.index(1)==t.index(1)else'neither'
        b=int(int(r['recipients'])==sizes[n])
        check(witness(n,k,m,b)and(f,n,k,m,b)in details,'example signature')
        u,v=r['award_baht'],r['contract_baht']
        check(all(not x or re.fullmatch(r'[0-9]+\.[0-9]{2}',x)for x in (u,v))and int(r['award_lists'])>=int(bool(u)),'amount format')
        e=bool(u and u==v)
        row=details[f,n,k,m,b]
        for j,d in enumerate([1,s==1,bool(u and v),e,e and s==1]):row[j]-=int(d)
    check(all(z==[0]*5 for z in details.values()),'all examples')
    tests=filing_tests29(cells)
    with (Path(base)/'filing_tests29.csv').open(encoding='utf-8-sig',newline='')as stream:
        check(list(csv.reader(stream))==[list(tests[0])]+[list(map(str,r.values()))for r in tests],'rule counts')
    return dict(filing_cells29=len(cells),filing_examples29=len(examples),filing_tests29=len(tests))

if __name__=='__main__':
    from pathlib import Path
    print(verify_filings29(Path(__file__).resolve().parent))

def rows29(base,name):
    from pathlib import Path
    import csv
    with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def compare29(base):
    table=rows29(base,'order_chain29')
    answer=[]
    for subset in ['all','specific','selection','electronic']:
        a=[x for x in table if subset=='all'or x['method']==subset]
        for tag,k in [('book','book_satang'),('form','form_satang'),('budget','budget_satang')]:
            ref=sum(int(x[k])for x in a)
            award=sum(int(x['award_satang'])for x in a)
            answer.append(dict(scope=subset,reference=tag,records=len(a),base_satang=ref,agreed_satang=award,gap_satang=ref-award,exact=sum(x[k]==x['award_satang']for x in a)))
    return answer
def trail29(base):
    import re
    from datetime import date
    def need(x):
        if not x:raise ValueError('v15.29 source or reconciliation check failed')
    def rows(n):return rows29(base,n)
    def days(a,b):return (date.fromisoformat(b)-date.fromisoformat(a)).days
    def key(s):return bool(re.fullmatch('[a-f0-9]{64}',s))
    files={x['record']:x for x in rows('buyer_files29')}
    need(len(files)==32 and all(key(x['sha256']) and x['source'].startswith('https://')for x in files.values()))
    book={x['sequence']:x for x in rows('buyer_scope28')}
    orders={x['sequence']:x for x in rows('order_chain29')}
    need(len(orders)==7 and orders.keys()==book.keys())
    for n,r in orders.items():
        b=book[n]
        need([b[k] for k in ('method','workbook_date','reference_satang','agreed_satang')]==[r[k]for k in ('method','book_date','book_satang','award_satang')])
        need(r['priced']<=r['announced']<=r['book_date']and days(r['announced'],r['book_date'])==int(r['days_to_book']))
        need(int(r['budget_satang'])>=int(r['form_satang'])and int(r['form_satang'])-int(r['award_satang'])==int(r['gap_satang']))
        for role in ('form','notice'):need(files[r[role]+'.pdf']['sequence']==n)
        if r['project']:
            need(files[r['project']+'-dga.json']['sequence']==n)
            need(days(r['announced'],r['dga_date'])==int(r['days_to_dga']) and r['dga_finish']>=r['dga_date'])
        else:need(n=='86' and not r['dga_date'] and not r['days_to_dga'] and not r['dga_finish'])
    need({n for n,r in orders.items() if r['book_satang']!=r['form_satang']}=={'86','114'})
    need(sum(int(r['award_satang'])for r in orders.values())==26238999600)
    need(sum(int(r['gap_satang'])for r in orders.values())==58310000)
    need(rows('reference_totals29')==[{k:str(v)for k,v in x.items()}for x in compare29(base)])
    prior=rows('prior_orders29')
    need({r['sequence']for r in prior}=={'40','41','61'})
    for x in prior:
        t=orders[x['sequence']]
        need('prior-'+x['period']+'.xlsx'in files)
        need(days(x['signed'],t['priced'])==int(x['days_to_form']) and x['amount_satang']==t['award_satang']==t['form_satang'])
        need(int(x['amount_satang'])-int(x['months'])*int(x['unit_satang'])==int(x['difference_satang'])==800)
    eb=rows('ebid_terms29')
    need(len(eb)==2 and {r['sequence']for r in eb}=={'114','118'})
    for r in eb:
        n=r['sequence'];t=orders[n]
        need(t['priced']<=r['invitation']<r['bid_day']<t['announced'])
        need(days(r['bid_day'],t['announced'])==int(r['bid_to_award']))
        need(days(r['bid_day'],t['dga_date'])==int(r['bid_to_dga']))
        need(int(t['budget_satang'])==20*int(r['security_satang']))
        need(int(t['award_satang'])*int(r['contract_pct'])==100*int(r['scenario_satang']))
        need(int(r['second_satang'])>int(t['award_satang'])and r['valid_days']=='120')
        need((r['first_token']=='malformed')==(n=='118'))
        p=[x for x in rows('tender_objects29')if x['sequence']==n]
        need(len(p)==4 and all(key(o['archive_sha256'])and key(o['pdf_sha256']) for o in p))
        a={x['part']:x for x in p}
        need(a['draft_scope']['pdf_sha256']==a['issued_scope']['pdf_sha256'])
        need(a['draft_scope']['archive_sha256']!=a['issued_scope']['archive_sha256']==a['terms']['archive_sha256']==a['invitation']['archive_sha256'])
    v=rows('document_views29')
    need(len(v)==16)
    for n in ('45','70','73','77'):
        g=[r for r in v if r['sequence']==n]
        need({x['link'] for x in g}=={'accept','deliver','pay','summary'})
        need(all(x['role']=='contract_summary'and x['project']+'-index.json'in files for x in g))
        for k,expect in [('raw_sha256',4),('cells_sha256',1),('text_sha256',1)]:
            need(all(key(r[k])for r in g) and len({r[k]for r in g})==expect)
    print('PASS seven pricing histories, two archived tender packages, four sets of link targets and three reference definitions. Inspect source PDFs independently.')
if __name__=='__main__':
    from pathlib import Path
    trail29(Path(__file__).resolve().parent)

"""Offline remittance and cash tests on the published office totals."""
def verify_amounts30(base):
    import csv, hashlib, io
    from pathlib import Path
    pins = {
        'fine_controls29':'c2e7ea37577a314287c91051d22a2f093e66d73a53a6fdd08ded8cbdd89368a0',
        'security_bridge29':'271bcb1a63af805a160ce5995c8b82d62f88276dc7114c89038762c4b3e9a5a9',
        'security_sources29':'823b37f11141f67d73680b06c41f3395173392a0deb01461157359713121d35f',
        'office_trace':'f4c565faac1bce26382d3608cacec08e170d7c5ade19f31dec78f2f798cbe66e',
        'later_entries28':'dbd79296d481e18170b7d5e310db2c6caa77665ed92a91594d0ec2ef0defa756',
        'progress':'93c2555ab49f33134b2bd42e575a8839c703a01657d6e498e527b711fa0bbeae',
        'posting_tests30':'78f58821941cd4e97a58420a58e20b13c7d10d4fcbc1aaf96353cb97dae8f631',
        'source_lines30':'062964fc580ebb52518acc23e42f50d796ab31f038fb37f08ae15fb8fe745b98'
    }
    def check(ok,msg):
        if not ok:
            raise ValueError('amounts30 '+msg)
    def load(key):
        data=(Path(base)/(key+'.csv')).read_bytes()
        check(hashlib.sha256(data).hexdigest()==pins[key],key+' hash')
        return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig')),strict=True))
    def amount(row,key):
        return int(row[key+'_satang'])
    t={key:load(key) for key in pins}
    rows=t['source_lines30']
    kh=[r for r in rows if r['unit']=='Khorat']
    ud={r['period']:r for r in rows if r['unit']=='Udon'}
    check((len(rows),len(kh),len(ud))==(73,24,49),'office coverage')
    progress={r['id']:r for r in t['progress']}
    fine={r['period']:r for r in t['fine_controls29'] if r['benchmark'] in ('','printed')}
    prior={r['period']:r for r in t['later_entries28'] if r['office']=='target'}
    first,=[r for r in t['office_trace'] if r['period']=='2022-09' and r['unit']=='Udon' and r['ledger_item']=='guarantees']
    prior['2022-09']=dict(first,sha256=first['file_sha256'])
    check(set(prior)==set(ud) and '2025-10' not in ud,'wrong unit')
    values={}
    for p,r in ud.items():
        q=prior[p]
        check((q['sha256'],q['source'].split('#')[0])==(r['sha256'],r['source']),p+' source')
        for side in ('credit','debit'):
            check(amount(q,side)==amount(r,'guarantees_'+side),p+' guarantees')
        if not r['returns_page'] or not r['income_page']:
            check(not r['residual_satang'],p+' missing')
            continue
        rem=amount(r,'clearing_debit')-amount(r,'returns_credit')-amount(r,'income_credit')+amount(r,'income_debit')
        check(rem==amount(r,'residual'),p+' residual')
        values[p]=rem
    check(set(ud)-set(values)=={'2022-10','2023-10'},'missing rows')
    check((sum(x==0 for x in values.values()),sum(x<0 for x in values.values()))==(35,4),'controls')
    check(sum(x==0 and amount(ud[p],'guarantees_credit')>0 for p,x in values.items())==7,'positive guarantees')
    docs={r['measure']:r for r in t['security_sources29'] if r['measure']!='office'}
    bid=int(docs['bid_security']['value'])
    contract,rem=divmod(int(docs['award']['value'])*int(docs['contract_security']['value']),100)
    august,september='2026-08','2026-09'
    check(rem==0 and docs['submission']['value'][:7]==august and docs['bid_security']['date']>progress['63107292670']['delivered'],'dates')
    check([p for p,x in values.items() if x==bid]==[august] and values[september]==0,'bid comparison')
    check(sorted(values.values())[-2]==values['2026-07']==4786670,'next largest')
    a=ud[august]
    check(amount(a,'cash_debit')==18964<contract<bid<=amount(a,'clearing_debit')<bid+contract,'cash caveat')
    check(values[september]-amount(ud[september],'income_debit')==-190000,'gross variation')
    for r in t['security_bridge29']:
        u=ud[r['period']]
        check(amount(r,'credit')==amount(u,'guarantees_credit') and amount(r,'debit')==amount(u,'guarantees_debit'),'bridge')
    check(amount(a,'guarantees_credit')-values[august]==contract and amount(ud[september],'guarantees_debit')==bid,'later amounts')
    check(values['2022-09']==0 and amount(ud['2022-09'],'guarantees_debit')==amount(progress['63107292670'],'other'),'earlier amount')
    trials=[]
    for i,r in enumerate(kh):
        period=r['period']
        check(period==f'{2019+(9+i)//12}-{(9+i)%12+1:02d}',period+' month')
        q=fine[period]
        credit=amount(r,'fines_credit')
        check(q['source']==r['source']+'#page='+r['fines_page'] and q['file_sha256']==r['sha256'] and amount(q,'credit')==credit,period+' fines')
        if not credit:
            continue
        clear=cash=0
        for months,s in enumerate(kh[i:i+12],1):
            clear+=amount(s,'clearing_debit')
            cash+=amount(s,'cash_debit')
            trials.append(['Khorat',period,s['period'],months,credit,clear,max(0,credit-clear),cash,max(0,credit-cash)])
    check(len(trials)==50 and [list(map(str,x)) for x in trials]==[list(x.values()) for x in t['posting_tests30']],'windows')
    target=amount(progress['61077369414'],'other')
    pair=[sum(min(amount(r,'cash_debit'),amount(r,'clearing_debit')) for r in kh[1:n+1]) for n in range(1,13)]
    check(amount(kh[1],'fines_credit')==target and pair[-2:]==[28084466,33784466] and pair[-2]<target<=pair[-1],'paired windows')
    check([next(r[2] for r in trials if r[1]=='2019-11' and r[j]==0) for j in (6,8)]==['2020-08','2020-10'],'separate ceilings')
    return {k:len(t[k]) for k in ('source_lines30','posting_tests30')}

if __name__=='__main__':
    from pathlib import Path
    print(verify_amounts30(Path(__file__).resolve().parent))

"""Check the released ACT auction comparisons using only Python's standard library."""
def verify_filings30(base):
    import csv,hashlib,re
    from collections import Counter
    from decimal import Decimal
    from pathlib import Path
    def need(ok,msg):
        if not ok:raise ValueError('ACT auctions, '+msg)
    def read(name,sha):
        p=Path(base)/(name+'.csv')
        need(hashlib.sha256(p.read_bytes()).hexdigest()==sha,name+' digest')
        with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
    a=read('filing_sources30','cc45825e41660c6a266e5d1f67fb5b56a0fde116ef5c456046a9212f36e9b958')
    t=read('filing_tests30','4708fa04a320dcaff975647d359ed115cef89fcfcb8d9bc65349932e5cda2144')
    e=read('filing_evidence30','b9590ed6f5f9f9b0cec3bf48b935805dc84d99cb0383c9d566c6bb108638775b')
    docs=read('filing_files27','4ebcfc6bc499cb5eaa5590d8d77a06d7871c76c705c01fe3ed1cd5d0f5dce440')
    prior=read('filing_shapes28','614207c281e5b03fab880fbae5d93f68c69271dfcd2a95f1ddcb47e244fde52c')
    pairs=read('filing_pairs27','1f4a32e370ce55daa2d4667aa7da87165a00ea8890deaa0fdcf9af23d98ea761')
    floors=read('opening_floor','541f143b5325e9c6fc827bec2292790348be1fbd17cc72d5d1ed40c615adc5db')
    reports=read('report_check','a26e5d6a7ec7ddfed267b9abfc913515ca14f6d88d34d769a9f66bb19706bc4b')
    rows=read('row_order','d61ebb733834e9bdf17c9f057d2f37634a941bc9c59411f2f0809d7f91057527')
    for floor in floors:
        pid=floor['id']
        report,=[x for x in reports if x['id']==pid]
        info,=[x for x in rows if x['id']==pid]
        need(info['role']=='unnamed'and info['confirmed_receipt_links']=='0'and report['award_key_in_offers']=='no','target links')
        need(int(floor['filings'])==int(info['filings'])==int(report['offer_rows'])+1 and
             int(floor['minimum_satang'])==int(report['contract_satang'])<int(floor['visible_min_satang'])==int(report['minimum_visible_satang']),'opening reports')
    charts={r['object_name']:r for r in docs if '2021'in r['object_name']}
    objects={r['object_name']:int(r['records'])for r in a}
    paired={r['id']:r for r in pairs if r['object_name']in charts}
    totals=Counter()
    for r in prior:
        if r['object_name']in charts:totals[r['object_name'],r['role']]+=int(r['projects'])
    checks={}
    for r in t:
        key=r['object_name'],r['role']
        v=list(map(int,list(r.values())[2:]))
        n,readable,used,same,blank,extra,linked,once,diff,low,equal,two,eight=v
        need(n==totals[key]and n>=readable>=used>=max(same,blank,extra)and
             min(same,blank,extra)>=linked>=once>=diff>=low>=equal>=two+eight>=0,'nested counts')
        checks[key]=v
    need(len(t)==len(checks)==len(totals)==6 and len(objects)==len(charts)==3,'file coverage')
    seen=set();occupied=set();counter=Counter()
    for r in e:
        pid=r['id'];role=r['role']
        need(pid not in seen and pid not in {z['id']for z in floors},'example identity')
        seen.add(pid)
        fn='act_document_2021_split_'+r['document_split']+'.csv'
        src='act_auction_2021_split_'+r['auction_split']+'.csv'
        rec=int(r['document_record']);start=int(r['first_record']);k=int(r['price_rows'])
        need(0<rec<=int(charts[fn]['projects'])and start>=1 and k>=2 and start+k-1<=objects[src],'coordinates')
        for pos in range(start,start+k):
            need((src,pos)not in occupied,'disjoint spans')
            occupied.add((src,pos))
        n=int(r['filings']);q=int(r['qualified'])
        need(n>=q>=1 and role==('pair'if pid in paired else'named'),'cohort')
        if role=='pair':
            p=paired[pid]
            need((fn,rec,n,q)==(p['object_name'],int(p['data_record']),int(p['filings']),int(p['qualified'])),'paired example')
        blank=r['last_empty']=='1';slot=int(r['seller_row']or '0')
        need((slot!=0)==(int(r['seller_keys'])==1)==bool(r['seller_row_baht'])and 0<=slot<=k,'seller row')
        def money(s):
            need(bool(re.fullmatch(r'[0-9]+\.[0-9]{2}',s)),'amount')
            return Decimal(s)
        final=money(r['last_baht']);minimum=money(r['earlier_min_baht']);amount=money(r['contract_baht'])
        val=money(r['seller_row_baht'])if slot else None
        need(not slot or (slot<k and val>=minimum) or (slot==k and not blank and val==final),'key price')
        extra=k==n+1;match=extra and blank and amount==final;once=match and 0<slot<k
        low=once and final<minimum;equal=low and n==q
        need(role=='pair'or low,'named controls')
        signature=[1,1,1,final==amount,blank,extra,match,once,once and val!=final,low,equal,equal and n==2,equal and n==8]
        for j,v in enumerate(signature):counter[fn,role,j]+=int(v)
    need(seen.issuperset(paired)and len(paired)==45 and len(seen)==313,'evidence coverage')
    for (f,role),v in checks.items():
        for j,value in enumerate(v):
            actual=counter[f,role,j]
            need(actual==value if role=='pair'or j>=9 else actual<=value,'replayed counts')
    return dict(filing_evidence30=len(e),filing_tests30=len(t),filing_sources30=len(a))

if __name__=='__main__':
    from pathlib import Path
    print(verify_filings30(Path(__file__).resolve().parent))

def read30(base,name):
    import csv
    from pathlib import Path
    with (Path(base)/(name+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def tests30(base):
    data=[x for x in read30(base,'matched_orders30')if x['project']]
    answer=[]
    for k in ('all','same_day','march','non_march','one_component','omit_88'):
        a=[x for x in data if k=='all' or (k=='same_day' and x['book_day']==x['signed'])or (k=='march' and x['period']=='2026-03') or (k=='non_march' and x['period']!='2026-03')or(k=='one_component' and x['components']=='1')or(k=='omit_88' and x['sequence']!='88')]
        b={}
        for field in ('budget','reference','agreement'):
            b[field+'_equal']=sum(r['book_'+field+'_satang']==r['dga_'+field+'_satang']for r in a)
        answer.append(dict(scope=k,records=len(a),day_equal=sum(r['book_day']==r['signed']for r in a),**b,
         joint_equal=sum(r['book_day']==r['signed']and all(r['book_'+u+'_satang']==r['dga_'+u+'_satang']for u in ('budget','reference','agreement'))for r in a),
         gap_satang=sum(int(r['dga_agreement_satang'])-int(r['book_agreement_satang'])for r in a),
         sum_abs_satang=sum(abs(int(r['dga_agreement_satang'])-int(r['book_agreement_satang']))for r in a)))
    return answer
def verify_monthly30(base):
    from datetime import date
    import re
    def need(x):
        if not x:raise ValueError('Public e-bid comparisons disagree with the frozen data')
    def rows(n):return read30(base,n)
    def digest(v):return re.fullmatch('[0-9a-f]{64}',v)
    docs={x['record']:x for x in rows('buyer_files30')}
    need(len(docs)==69 and all(x['url'].startswith('https://')and digest(x['sha256'])for x in docs.values()))
    a=rows('matched_orders30');b=rows('contract_lines30');c=rows('offer_checks30');o=rows('offer_rows30')
    need([len(z)for z in (a,b,c,o)]==[32,35,7,22])
    need(len(set(x['sequence']for x in a))==32 and len(set(x['project']for x in a if x['project']))==31)
    d={x['sequence']:x for x in a};ee={x['id']:x for x in rows('benchmark')}
    for r in a:
        n=r['sequence'];k=r['project']
        need(r['period']+'.xlsx'in docs and r['sheet']=='3')
        if not k:
            need(n=='80'and not r['signed'] and all(not v for j,v in r.items()if j.startswith('dga_')))
            continue
        need(docs[k+'-dga.json']['sequence']==n and ee[k]['fy']=='2569'and ee[k]['method']=='EB')
        need(ee[k]['satang']==r['dga_agreement_satang'])
        detail=[v for v in b if v['project']==k]
        need(len(detail)==int(r['components']) and all(v['sequence']==n and int(v['equals_project'])==int(v['line_satang']==ee[k]['satang'])for v in detail))
        if n in ('78','88'):
            need(sum(int(x['line_satang']) for x in detail)==2*int(r['dga_agreement_satang']))
        else:need(len(detail)==1 and detail[0]['equals_project']=='1')
    need(rows('comparison_tests30')==[{k:str(v)for k,v in x.items()}for x in tests30(base)])
    need({x['sequence']for x in a if x['project']and x['book_agreement_satang']!=x['dga_agreement_satang']}=={'76','88','94','103'})
    need({x['sequence']for x in a if x['project']and x['book_day']!=x['signed']}=={'85','88','107'})
    for x in c:
        n=x['sequence'];rr=d[n]
        need(x['project']==rr['project']and digest(x['project_hash'])and digest(x['result_hash']))
        need(x['book_agreement_satang']==rr['book_agreement_satang'] and x['dga_agreement_satang']==rr['dga_agreement_satang'])
        sub=[z for z in o if z['sequence']==n]
        need(len(sub)==int(x['results'])and [int(y['result_row'])for y in sub]==list(range(1,len(sub)+1)))
        seller,=[z for z in sub if z['seller']=='1']
        need(seller['result_row']==x['seller_row']and seller['offered_satang']==x['submitted_satang']and seller['agreed_satang']==x['egp_agreement_satang'])
        need(all(z['project']==x['project']and z['passed']=='1' and (z['seller']=='1')==bool(z['agreed_satang'])for z in sub))
        for y in sub:
            if y['link_state']=='matched':need(y['monthly_slot']and y['monthly_price_satang']==y['offered_satang'])
            elif y['link_state']=='malformed':need(n=='118'and y['monthly_slot']=='1'and not y['monthly_price_satang'])
            else:need(n=='81' and not y['monthly_slot'])
    t=next(x for x in c if x['sequence']=='118');need(t['seller_row']=='2'and t['submitted_satang']==t['egp_agreement_satang']=='7660000000')
    for x in rows('award_notes30'):
        r=d[x['sequence']]
        need(x['project']==r['project']and x['record']+'.pdf'in docs and x['dga_satang']==r['dga_agreement_satang'] and x['book_satang']==r['book_agreement_satang'])
        need(int(x['book_minus_notice_satang'])==int(x['book_satang'])-int(x['notice_satang']))
        need((x['notice_satang']!=x['dga_satang'])==(x['sequence']=='115'))
        if x['sequence']=='115':need(int(x['notice_satang'])==4*int(x['dga_satang']))
    print('PASS 32 monthly records, 31 linked projects, 35 lines, 22 offers, nine notices and alternatives. Review original sources separately.')
if __name__=='__main__':
    from pathlib import Path
    verify_monthly30(Path(__file__).resolve().parent)

"""Portable arithmetic checks for conditional reporting scenarios, integer satang."""
def verify_amounts31(base):
    import csv, hashlib, io
    from pathlib import Path
    def ok(cond, reason):
        if not cond:
            raise ValueError("amounts31 " + str(reason))
    pins = {
        'amount_sources31':'3a1cd31e666de353731d662efd611053ad7616b1c82de5f66378429528e68712',
        'amount_tests31':'7de5fb15eebf516d4ffb66cd097a867a0d36d330ee7e40eb7de4a4fc1a81bcf6',
        'source_lines30':'062964fc580ebb52518acc23e42f50d796ab31f038fb37f08ae15fb8fe745b98',
        'clearing_flows':'a4c5bf229c76eea696e9f6e9030f35057bb7b7cd543de7569d0f53dfdf8fb7b2',
        'progress':'93c2555ab49f33134b2bd42e575a8839c703a01657d6e498e527b711fa0bbeae'
    }
    t = {}
    for key,sha in pins.items():
        raw=(Path(base)/(key+'.csv')).read_bytes()
        ok(hashlib.sha256(raw).hexdigest()==sha,key)
        t[key]=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig')),strict=True))
    prev={(r['unit'],r['period']):r for r in t['source_lines30']
          if (r['unit']=='Khorat' and int(r['fines_credit_satang'])) or r['period']=='2022-09'}
    books={k:{} for k in prev}
    guides=[]
    for r in t['amount_sources31']:
        if not r['gl']:
            guides.append((r['source'],int(r['page'])))
            continue
        k=r['unit'],r['period']
        ok((r['url'],r['sha256'])==(prev[k]['source'],prev[k]['sha256']),k)
        op,d,c,cl=[int(r[x+'_satang']) for x in ('opening','debit','credit','closing')]
        ok(op+d==cl+c and min(d,c)>=0 and r['gl'] not in books[k],k)
        if r['gl']=='total':
            ok(op==cl==(4465575842 if k[0]=='Udon' else 0) and d==c,k)
        books[k][r['gl']]=(op,d,c,cl)
    ok(guides==[('cg',1),('cg',6),('cg',25),('manual',1),('manual',29),('guide2016',31),('guide2016',32)],'guide pages')
    projects={r['benchmark']:int(r['final_satang'])-int(r['prior_satang']) for r in t['clearing_flows']}
    amounts={r['id']:int(r['other_satang']) for r in t['progress'] if r['other_satang']}
    expected=[]
    for (u,p),b in books.items():
        def debit(gl): return b[str(gl)][1]
        def credit(gl): return b[str(gl)][2]
        g=debit(2101010103)
        ap=credit(2101010102)
        fine=credit(4201020199)
        z=debit(5210010103)
        kh=u=='Khorat'
        old=prev[u,p]
        ok(tuple(int(old['clearing_'+side+'_satang']) for side in ('debit','credit'))==b['1101010112'][1:3],p)
        if kh:
            ok(fine==int(old['fines_credit_satang']),p)
            funds=min(credit(1101020501),debit(5210010105),credit(4308010101))
        else:
            funds=credit(4307010104)
        r=min(*b['1101010112'][1:3],*b['1101020601'][1:3])
        for mode in ['same_month','bank_carry']+([] if kh else ['four_budget_lines']):
            cap=min(g,sum(credit(key) for key in b if key.startswith('430701')) if mode=='four_budget_lines' else funds)
            carry=max(0,min(b['1101020601'][3],debit(1101020601)-r)) if mode=='bank_carry' else 0
            after=max(0,fine-carry)
            missing=max(0,after-z,after-cap-r)
            need='' if missing else max(0,after-r)
            expected.append([u,p,mode,'',fine,r,cap,z,missing,need,'','','','','',carry])
        if p=='2019-11':
            ok(g<=funds and fine==amounts['61077369414'] and g-ap==19082958,p)
            for benchmark in ['printed','dga']:
                q=projects[benchmark]
                for name,x in [('least_direct',max(0,g-ap,fine-r)),('all_direct',fine)]:
                    other=g-q
                    low,high=max(0,q+x-g),min(q,x)
                    gap=ap-g+x
                    ok(x<=g and 0<=fine-x<=r and fine<=z and gap>=0 and low<=high,p)
                    for y in [low-1,low,high,high+1]:
                        ok((min(y,x-y,q-y,other-x+y)>=0)==(low<=y<=high),p)
                        ok(q-y+other-x+y+gap==ap,p)
                    expected.append([u,p,name,benchmark,fine,r,g,z,0,x,q,other,low,high,gap,0])
    ok(len(books)==6 and len(expected)==17 and [list(map(str,x)) for x in expected]==[list(x.values()) for x in t['amount_tests31']],'scenario rows')
    return {k:len(t[k]) for k in ['amount_sources31','amount_tests31']}

if __name__=='__main__':
    from pathlib import Path
    print(verify_amounts31(Path(__file__).resolve().parent))

"""Offline ACT record type and seller-key checks. Standard library only."""
def verify_filings31(base):
    from collections import Counter
    from decimal import Decimal
    from pathlib import Path
    import csv,hashlib
    def check(x,reason):
        if not x:raise ValueError('ACT row types, '+reason)
    def read(name,sha):
        p=Path(base)/(name+'.csv')
        check(hashlib.sha256(p.read_bytes()).hexdigest()==sha,name+' digest')
        with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
    sources=read('filing_sources31','b9ad60119e809562114c40d1bae1f6d3e9c3bc52557aab4a620c10ea54331864')
    links=read('filing_links31','95f87a27c84e23efb3e4e1ae6fc58700dbf0fe5eddf9fea2ca5e526749f5a80e')
    tests=read('filing_types31','1ed229be6502f696e4727c0780e9cc2c5092b447fb071ed697d881559a1bf774')
    shape=read('filing_shapes28','614207c281e5b03fab880fbae5d93f68c69271dfcd2a95f1ddcb47e244fde52c')
    evidence=read('filing_evidence30','b9590ed6f5f9f9b0cec3bf48b935805dc84d99cb0383c9d566c6bb108638775b')
    earlier=read('filing_tests30','4708fa04a320dcaff975647d359ed115cef89fcfcb8d9bc65349932e5cda2144')
    archive=read('archived_roles','86f4f42a528f3cba065a8408a87e37f6d1d0968d2016201d3338404562f64e23')
    floors=read('opening_floor','541f143b5325e9c6fc827bec2292790348be1fbd17cc72d5d1ed40c615adc5db')
    reports=read('report_check','a26e5d6a7ec7ddfed267b9abfc913515ca14f6d88d34d769a9f66bb19706bc4b')
    first='62087576777'
    check({r['id']for r in floors}=={first,'66037298094'},'case identifiers')
    for r in floors:
        z,=[x for x in reports if x['id']==r['id']]
        check(z['award_key_in_offers']=='no'and int(z['offer_rows'])+1==int(r['filings'])
          and int(r['minimum_satang'])==int(z['contract_satang'])<int(z['minimum_visible_satang']),'opening comparison')
    span={}
    for r in sources:
        fn=r['object_name']
        _,ds,year,_,number=fn[:-4].split('_')
        check(r['url']=='https://storage.googleapis.com/act_opendata/opendata/master_data/ds_001/001/'+ds+'/'+year+'/'+fn+'?generation='+r['generation']+'&alt=media','object URL')
        span[ds,number,year]=int(r['records'])
    check(len(span)==len(sources)==24 and all(sum(v for (d,n,y),v in span.items()if y=='2023'and d==ds)==9 for ds in ('submit','passverification')),'source coverage')
    old={r['id']:r for r in evidence if r['role']=='pair'}
    seen=set();counts=Counter();occupied=set();triples=set()
    for r in links:
        pid=r['id'];role=r['role'];split=r['document_split'];key=(split,role)
        check(pid not in seen,'project repeated');seen.add(pid)
        y='2019'if role=='archive'else'2021'
        def pos(ds,prefix):
            n=r[prefix+'_split'];a=int(r[prefix+'_first']);length=int(r[prefix+'_rows'])
            check(0<a<=a+length-1<=span[ds,n,y],'source span')
            for j in range(a,a+length):
                check((ds,n,j)not in occupied,'overlap')
                occupied.add((ds,n,j))
        check(1<=int(r['document_record'])<=span['document',split,y],'document span')
        pos('submit','submit');pos('passverification','qualification')
        for field in ('submit','qualification'):
            v=int(r[field+'_hits']);i=int(r[field+'_position']or '0')
            check((v==1)==(i!=0) and 0<=i<=int(r[field+'_rows']),'key position')
        if role=='archive':
            z,=[x for x in archive if x['id']==pid]
            check(pid==first and r['submit_position']==r['qualification_position']==z['s0_selected_position']=='1'
                  and r['submit_rows']==r['qualification_rows']==z['flat_rows']=='8'and not r['auction_hits']and r['filing_tail']=='0','Sa Kaeo archive')
            continue
        pos('auction','auction')
        state=r['tail_key'];size=int(r['tail_key_length'])
        check(r['filing_tail']=='1'and(state=='blank')==(size==0)and r['role']in ('named','pair'),'filing label')
        pair=role=='pair'
        q=int(r['qualification_hits']);s=int(r['submit_hits']);a=int(r['auction_hits'])
        check(int(r['qualification_rows'])==int(r['qualified'])+int(not pair),'qualification labels')
        check(q==int(not pair and state=='same'),'typed key')
        check(pair or state in ('same','different'),'named selection')
        if pair:
            z=old[pid]
            check(all(z[x]==r[x]for x in ('document_split','document_record','filings','qualified','auction_split'))
               and r['auction_first']==z['first_record']and r['auction_rows']==z['price_rows']and r['auction_hits']==z['seller_keys']
               and int(r['contract_satang'])==Decimal(z['contract_baht'])*100,'prior paired prices')
            if state=='different':check(39<=size<=111,'different key length')
        triple=bool(s and (q or state=='same') and a)
        if pair and triple:
            triples.add(pid)
            check(int(r['filings'])==int(r['auction_rows'])==int(r['distinct_auction_keys'])==4 and r['submit_rows']=='3'
             and r['price_hits']=='2'and r['lower_prices']=='1'and r['qualification_hits']=='0','tied prices')
        values=[1,1,state=='blank',state=='different',state=='same',q>0,triple,bool(s and q and a),int(r['price_hits'])>1,1]
        for i,v in enumerate(values):counts[key,i]+=v
    check(seen.issuperset(old)and first in seen and len(old)==45 and len(seen)==154 and triples=={'63127123321','63127120832'},'example coverage')
    check(len(tests)==7,'test rows')
    for t in tests:
        split=t['document_split'];role=t['role'];key=(split,role)
        if role=='archive':continue
        fn='act_document_2021_split_'+split+'.csv'
        z,=[x for x in earlier if x['object_name']==fn and x['role']==role]
        suffix=sum(int(x['projects'])for x in shape if x['object_name']==fn and x['role']==role and x['comparison']=='suffix')
        values=list(map(int,list(t.values())[2:]))
        n,f,b,d,m,q,g,h,p,c=values
        check(n==int(z['projects'])and c==int(z['compared'])and n>=f==suffix==b+d+m and n>=g>=h and q>=h and c>=p,'group totals')
        for i,v in enumerate(values):
            live=counts[key,i]
            check(live==v if role=='pair'or i in (3,4)else live<=v,'detail totals')
    return dict(filing_types31=len(tests),filing_links31=len(links),filing_sources31=len(sources))
if __name__=='__main__':
    from pathlib import Path
    print(verify_filings31(Path(__file__).resolve().parent))

def verify_months31(base):
    import csv,hashlib
    from pathlib import Path
    from collections import Counter
    def need(t,k):
        if not t:raise ValueError('archive test '+k)
    def read(t):
        with (Path(base)/(t+'31.csv')).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
    a,b,c,d,e=map(read,['calendar','sheets','repeats','april','monthly_sources'])
    need(len(a)==21 and len(b)==58 and len(c)==3 and len(d)==6 and len(e)==48,'coverage')
    n=lambda x,k:sum(int(r[k]) for r in x if r[k])
    need(len({x['record'] for x in e})==48 and all(x['url'].startswith('https://') and len(x['sha256'])==64 for x in e),'files')
    seen=set()
    for i,x in enumerate(a):
        p=x['period']
        need(p==f'{2025+i//12}-{1+i%12:02}','period')
        q=[r for r in b if r['period']==p]
        need(len(q)==int(x['sheets']) and sum(y['headed']!=p for y in q)==int(x['mismatches']),'sheet headings')
        if not q:
            need(p=='2026-04'and x['excel_links']=='0'and not x['ebids'],'missing')
            continue
        z=hashlib.sha256(''.join(r['sheet_digest']for r in q).encode()).hexdigest()
        need(z==x['workbook_group'] and n(q,'ebids')==int(x['ebids']),'group')
        need((z in seen)==(p=='2026-03'),'repeat')
        seen.add(z)
    need(len(seen)==19 and n(a,'mismatches')==4 and n(b,'ebids')==60 and n([x for x in a if x['period']!='2025-05'],'ebids')==47,'totals')
    need([n(c,k)for k in ('compared','equal_exact','equal_trimmed')]==[317,316,317] and c[2]['different_cell']=='H20','cells')
    need([r['reference'] for r in d if r['method']=='EB']==['','87','96','98','99'] and all(r['agreement_cell']=='absent'for r in d),'form')
    need([r['reference'] for r in d if r['topic_match']==r['supplier_match']=='same']==['87','96','99'],'controls')
    need([r['reference']for r in d if r['dga_day']==r['printed_day']and r['topic_match']=='different']==['98'],'disagreement')
    print('PASS 21 months, 58 sheets, 317 occupied cells compared, 6 April rows. Source transcriptions require separate checks.')
if __name__=='__main__':
    from pathlib import Path
    verify_months31(Path(__file__).resolve().parent)


"""Independent calendar and office comparisons with integer satang."""
def verify_amounts32(base):
    import csv, io, hashlib, bisect
    from collections import Counter
    from pathlib import Path
    def need(x,where):
        if not x: raise ValueError('amounts32 '+str(where))
    def read(k,digest):
        b=(Path(base)/(k+'.csv')).read_bytes()
        need(hashlib.sha256(b).hexdigest()==digest,k)
        return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig')),strict=True))
    c=read('amount_contracts32','2ae54c038a46d867ab2777e63584ef167c6746663216a43bd3b7f1a33995e829')
    s=read('amount_sources32','ce0fa1343e473c299f69b7efe6a0a78f2fc3b81d37497d15b6eb265a13806c5d')
    l=read('amount_ledger32','53e33ee3edc6b0e2dfe50b5f353610de61b31742acf4e6790cbbf1f08db891cd')
    refs={x['key']:x for x in s}
    need(len(refs)==28 and len(set(x['id'] for x in c))==35,'coverage')
    need(sum(int(x['locator'].split()[0]) for x in s if x['key'].startswith('2562-'))==4040028,'archive')
    for r in c: need(0<int(r['record'])<=int(refs[r['source']]['locator'].split()[0]),r['id'])
    ledger={}
    for r in l:
        a,d,b,z=[int(r[k+'_satang'])for k in ('opening','debit','credit','closing')]
        need(a+d-b==z and min(d,b)>=0,r['gl'])
        ledger[r['period'],r['gl']]=(a,d,b,z)
    def line(t,g):return ledger[t,str(g)]
    octo,nov,aug,sep='2019-10','2019-11','2022-08','2022-09'
    for _,gl in (k for k in ledger if k[0]==octo):
        need(line(octo,gl)[3]==line(nov,gl)[0],gl)
    equipment=line(octo,1206010101)[1]
    need(line(octo,1206010102)==(0,equipment,equipment,0),'asset clearing')
    carry=-line(octo,2101010103)[3]
    need(line(nov,2101010103)==(-carry,carry,0,0),'claim carry')
    installed=[r for r in c if r['phimai_item'] and r['kind']=='goods']
    def amt(r):return int(r['contract_satang'])
    need(len(installed)==4 and sum(map(amt,installed))==equipment,'goods')
    need(all((x['signed'],x['listed_end'])==('2019-09-27','2019-10-27') for x in installed),'dates')
    for r in installed:
        if r['act_state']=='delivery_complete':
            for suffix in ['_award','_summary']:
                need(refs[r['id']+suffix]['observation']==r['signed']+' '+r['contract_satang']+' satang','copies')
    sept=[r for r in c if r['signed'].startswith('2019-09')]
    window=[r for r in c if r in sept or r['listed_end'].startswith('2019-10')]
    need((len(sept),len(window))==(11,15),'window')
    tests=[]
    def test(name,basis,ref,obs,result,project='61077369414'):
        tests.append([project,name,basis,ref,obs,obs-ref,result])
    for group,label in [(installed,'goods'),(sept,'signed_sep'),(window,'signed_sep_or_end_oct'),(c,'fy2562')]:
        def counts(rows):
            a=Counter([0])
            for r in rows:
                a.update({k+amt(r):v for k,v in a.items()})
            return a
        n=len(group)//2
        a=counts(group[:n]);b=counts(group[n:]);keys=sorted(b)
        need(sum(a.values())*sum(b.values())==1<<len(group),label)
        for name,ref in [('equipment',equipment),('printed',carry-(979540317-684053000)),('dga',carry-(988133000-684053000))]:
            matches=sum(v*b[ref-k] for k,v in a.items())
            if matches:closest=ref
            else:
                closest=0
                for x in a:
                    if x>ref*2:continue
                    i=bisect.bisect_left(keys,ref-x)
                    for y in keys[max(0,i-1):i+1]:
                        closest=min(closest,x+y,key=lambda z:(abs(z-ref),z))
            test(name,label,ref,closest,str(matches)+'_exact')
    clearing=line(octo,1205040102)[1]
    debit,credit=line(octo,2101010103)[1:3]
    other=credit-clearing-equipment
    for name,group in [('printed',979540317-684053000),('dga',988133000-684053000)]:
        test('construction',name,group,line(octo,1211010101)[1],'office_debit')
        test('other_carry',name,carry-group,other,'if_equipment_cleared')
        need(debit==(clearing-group)+equipment+other-(carry-group),name)
    diff=lambda gl:line(sep,gl)[0]-line(aug,gl)[3]
    need(diff(2101010103)==0 and line(sep,1206160101)==(34068000,0,34068000,0),'Udon')
    test('boundary','equipment_and_clearing',-diff(1211010101),diff(1206160101)+diff(1211010102),'offset','63107292670')
    test('turnover','equipment_and_clearing',line(sep,1211010101)[1],line(sep,1206160101)[2]+line(sep,1211010102)[2],'offset','63107292670')
    expected=[[str(v) for v in row] for row in tests]
    got=read('amount_tests32','aed42a396cbd01f1794ed1212e0c25cd4912d8d41b3130a554f6a1da5ecbc619')
    need([[x[q]for q in 'id test basis reference_satang observed_satang difference_satang result'.split()] for x in got]==expected,'scenarios')
    return True
if __name__=='__main__':
    from pathlib import Path
    p=Path(__file__).resolve().parent
    print(verify_amounts32(p if (p/'amount_tests32.csv').exists() else p/'data'))

"""Offline tests for ACT panels and printed e-GP labels. Standard library only."""
def verify_filings32(base):
    from pathlib import Path
    import csv,hashlib,re
    def need(ok,msg):
        if not ok:raise ValueError('Filing comparison, '+msg)
    def table(name,digest):
        p=Path(base)/(name+'.csv')
        need(hashlib.sha256(p.read_bytes()).hexdigest()==digest,name+' digest')
        with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
    filing_sources32=table('filing_sources32','a1f21f14baf2a4eeed380d4c4390c1e81c8e718058284d42f307c5aa9572c30d')
    filing_panels32=table('filing_panels32','48f309ecb41334ea4bece6a1c4972cf32fb3d1c449c4354eef9049a74fe5b7ec')
    filing_groups32=table('filing_groups32','7755d969b16dcd6fa3eb79a17a9027deadde0872e6097c6ed5b1ec610e912ed8')
    filing_repeats32=table('filing_repeats32','2cbb96687858936c7519e5ce5492bbeb1d1cbf1d6ee58620bda7fc4835784485')
    report_check=table('report_check','a26e5d6a7ec7ddfed267b9abfc913515ca14f6d88d34d769a9f66bb19706bc4b')
    opening_floor=table('opening_floor','541f143b5325e9c6fc827bec2292790348be1fbd17cc72d5d1ed40c615adc5db')
    source_files=table('source_files','917efe990db2908a5e6be1ab8c9d67ba82f84467df5394f2660c541ce7b85652')
    archived_slots=table('archived_slots','e1dc960861ef634ca1bb42e3ac5ba0a98c50761bad6d946d2544f3200f5cbfdb')
    filing_files27=table('filing_files27','4ebcfc6bc499cb5eaa5590d8d77a06d7871c76c705c01fe3ed1cd5d0f5dce440')
    sa='62087576777'
    to='66037298094'
    sources={r['source']:r for r in filing_sources32}
    need(len(sources)==16,'source coverage')
    for k in (sa,to):
        r,=[x for x in report_check if x['id']==k]
        z=sources['report'+k]
        m,=[x for x in opening_floor if x['id']==k]
        need(z['sha256']==r['report_sha256']and z['records']==m['filings']and int(z['records'])==1+int(r['offer_rows']),'printed report')
        need(int(m['visible_min_satang'])-int(m['minimum_satang'])==int(m['gap_satang'])>0,'opening')
    for r in source_files:
        if r['id']==sa and r['dataset']!='ds_001_001':
            t,=[x for x in sources.values()if x['object_name']==r['object_name']]
            need(t['sha256']==r['sha256'],'source generation')
    p=filing_panels32
    need(len(p)==8 and len({r['recipient']for r in p})==8,'recipient links')
    for n,r in enumerate(p,1):
        t,=[x for x in archived_slots if x['id']==sa and x['archived_filing']==str(n)]
        need(r['id']==sa and r['filing']==str(n) and (r['qualification'],r['offer'])==(t['archived_qualification'],t['printed_offer']),'position')
        need(r['recipient_filing_label']=='1' and 1<=int(r['recipient'])<=32,'recipient')
        need(r['contract_key']==str(int(n==1)) and r['offer_key']=={'contract':'','offer':'1','label_only':'0'}[t['key_support']],'offer key')
        if n>1:need(r['qualification_offer_label']=='1'and int(r['qualification'])==int(r['offer'])+1,'printed order')
    need(sum(int(r['filing_qualification_label'])for r in p)==3,'flat name')
    need([(r['offer'],r['key_digits'])for r in p if r['offer_key']=='0']==[('5','29'),('4','40')],'key length')
    rows=filing_repeats32
    need({(r['id'],r['offer'])for r in rows}=={(k,str(n)if n else'')for k,m in [(sa,8),(to,2)]for n in range(m)},'offer coverage')
    seen=set()
    for r in rows:
        need(r['role']==('offer'if r['offer']else'contract'),'role')
        counts=[]
        for tag in ('same','other','empty'):
            loc=r[tag+'_records'].split()
            need(int(r[tag])==len(loc),'record counts')
            for item in loc:
                need(bool(re.fullmatch(r'S[0-9]+R[0-9]+',item)),'locator schema')
                split,rec=item[1:].split('R')
                need(0<int(rec)<=int(sources['passverification'+split]['records'])and item not in seen,'source position')
                seen.add(item)
            counts.append(len(loc))
        need(sum(counts)==int(r['other_projects']),'other projects')
        if counts[1]:need(r['id']==sa and r['offer']in('4','5'),'conflicting key')
        if r['role']=='offer'and (r['offer']in('4','5')or r['id']==to):
            need(counts==([2,0,6]if r['id']==to else [7,7,4]if r['offer']=='4'else[1,1,0]),'key contrast')
    cells=filing_groups32
    def total(kind,field='projects'):
        return sum(int(r[field]) for r in cells if r['scope']==kind)
    cohort,=[r for r in filing_files27 if r['object_name']==sources['document49']['object_name']]
    need(total('named')==int(cohort['one_contract'])-int(cohort['blank_pairs'])==1256,'named projects')
    need((total('reverse_1'),total('reverse_2'))==(5,4),'reverse order')
    need(total('named','recipient_filing_label')==total('named','recipient_filing_key')==1247,'recipient and filing labels')
    need(total('named','two_labels')==469,'two labels')
    for r in cells:
        if r['scope']=='archive':continue
        n=int(r['projects'])
        need(0<=int(r['two_labels'])<=int(r['winner_filing_label'])<=int(r['winner_contract_key'])<=n,'winner labels')
        need(int(r['two_labels'])+int(r['filing_qualification_label'])<=int(r['recipient_filing_key'])<=n,'qualification labels')
    tallies={r['key_rule']:int(r['units'])for r in cells if r['scope']=='archive'}
    need(tallies['multiple_13']<=tallies['multiple_keys']<=tallies['with_key']<=tallies['typed_rows']<=sum(int(v['records'])for k,v in sources.items()if k.startswith('passverification')),'archive counts')
    need(tallies['multiple_13']==29 and tallies['with_13']==5575,'different 13-digit keys')
    return dict(filing_sources32=len(sources),filing_panels32=len(p),filing_groups32=len(cells),filing_repeats32=len(rows))
if __name__=='__main__':
    from pathlib import Path
    print(verify_filings32(Path(__file__).resolve().parent))

def verify_review32(base):
    import csv,hashlib,decimal
    from collections import Counter,defaultdict
    from pathlib import Path
    def read(n):
        with (Path(base)/(n+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
    def need(t,k):
        if not t:raise ValueError('review32 '+k)
    c=read('amount_contracts32')
    v=[int(x['contract_satang'])for x in c]
    need(len(v)==35 and min(v)>0,'positive contracts')
    def sums(i,j):
        q={0:[()]}
        for k in range(i,j):
            both=defaultdict(list)
            for a,l in q.items():
                both[a]+=l
                if a+v[k]<=91378350:both[a+v[k]]+=[b+(k+1,)for b in l]
            q=both
        return q
    L,R=sums(0,17),sums(17,35)
    allsets={a+b for t,opts in L.items()for a in opts for b in R.get(91378350-t,[])}
    observed=read('equipment_sets32')
    need(len(observed)==len(allsets)==47,'matches')
    for i,(s,r) in enumerate(zip(sorted(allsets,key=lambda a:(len(a),a)),observed),1):
        need(r['combination']==str(i) and r['members'].split()==['P'+c[i-1]['source'].split('-')[1]+'R'+c[i-1]['record']for i in s] and int(r['contracts'])==len(s),'membership')
        m=[c[k-1]for k in s]
        need(sum(v[k-1]for k in s)==int(r['total_satang'])==91378350,'debit')
        need(int(r['all_september'])==all(x['signed'].startswith('2019-09')for x in m),'signed')
        need(int(r['all_window'])==all(x['signed'].startswith('2019-09') or x['listed_end'].startswith('2019-10')for x in m),'window')
        need(int(r['curtains'])==any(x['id']=='62097649964'for x in m),'item')
    need([sum(int(r[k]) for r in observed)for k in ('all_september','all_window','curtains')]==[1,1,8] and set.intersection(*(set(u)for u in allsets))=={1,2},'sensitivity')
    rows=read('order_links32')
    need(len(rows)==len({x['sequence'] for x in rows})==32,'order count')
    for r in rows:
        need(r['fy']=='2568'and r['state']==('matched'if r['month']and r['project']else 'service_only'if r['project']else 'book_only'),'link')
        if r['state']=='matched':
            need(int(r['dga_satang'])-int(r['book_satang'])==int(r['dga_minus_book_satang']),'amount')
        else:need(r['dga_minus_book_satang']=='','nullable')
    counts=read('method_counts32')
    for x in counts:
        k=x['scope'];terms=['e-bidding','e-biddinf','e-biding']
        allowed=dict(exact=terms[:1],june=terms[1:2],july=terms[2:],variants=terms[1:],expanded=terms)[k]
        group=[r for r in rows if r['method_token'] in allowed];a=[r for r in group if r['project']]
        g=sum(r['book_satang']==r['dga_satang']for r in a)
        need([int(x[c])for c in ('rows_total','linked','outside','day_match','value_match','distinct_differences')]==[len(group),len(a),len(group)-len(a),sum(r['book_signed']==r['dga_signed']for r in a),g,len(a)-g],'counts')
    need(len(counts)==5 and len(read('buyer_sources32'))==58,'source count')
    offers=read('offer_rows32');agreements=read('portal_lines32');sources=read('portal_files32')
    need((len(offers),len(agreements),len(sources))==(14,4,7),'portal')
    win={}
    for k in {r['project'] for r in offers}:
        r=[x for x in offers if x['project']==k];b,=[x for x in r if x['selected']=='1']
        need(b['qualified']=='1'and b['offered_satang']==b['agreed_satang']and all((x['selected']=='1')==bool(x['agreed_satang'])for x in r),'awards')
        win[k]=int(b['agreed_satang'])
        need(sum(1 for f in sources if f['project']==k and f['view']=='result')==1,'results')
    need(win=={'68109195150':2863900000,'68069511395':385000000,'67109033360':3512289000,'68109072201':3390888800,'67059626749':1877700000},'marked offers')
    need(sum(int(u['value_satang'])for u in agreements if u['sequence']=='103' and u['ordinal']!='1')==win['67109033360'],'components')
    need(all(win[z['project']]==int(z['value_satang'])for z in agreements if z['ordinal']=='1'),'agreements')
    need(any(r['project']=='68069511395'and r['pricing_rule']=='price_quality'and r['procurement_fy']=='2568'for r in sources),'decision basis')
    print('PASS 47 equipment sets, 32 order references, five method filters, 14 offers and four contract rows. Confirm source transcriptions separately.')
if __name__=='__main__':
    from pathlib import Path
    verify_review32(Path(__file__).resolve().parent)


"""Offline Udon archive, equipment and report comparisons. All amounts use satang."""
def verify_amounts33(base):
    import bisect, csv, hashlib, io, re
    from collections import Counter
    from datetime import date
    from pathlib import Path
    def need(ok, where):
        if not ok:
            raise ValueError('amounts33 '+str(where))
    def load(key,digest):
        b=(Path(base)/('amount_'+key+'33.csv')).read_bytes()
        need(hashlib.sha256(b).hexdigest()==digest,key)
        return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig')),strict=True))
    s=load('sources','42a62352910e00f2aff0f74d643a1cb0999722ba834ab8cda3b3c267f472ca6e')
    c=load('contracts','6f20a46ed1eab64d61a3cde99dba4cec525264c1563028aa4528dfb8e86d00fe')
    a=load('assets','8a3ca0001ae58c83e05748762c3bd1a97795508795ad84e3922b40fe6aab5302')
    tests=load('tests','c087fe057fb0601ed626ebd369209348aec7424b42604e3999734f1dfd51d39a')
    src={x['key']:x for x in s}
    need(len(src)==len(s)==72 and all(x['url'].startswith('https://') and re.fullmatch('[a-f0-9]{64}',x['sha256']) for x in s),'sources')
    parts=[src['2565-'+str(i)] for i in range(1,11)]
    cols=['records','excise_rows','udon_rows','regional_rows','branch_rows','project_rows']
    need([sum(int(x[k]) for x in parts) for k in cols]==[4762677,2075,22,20,0,0],'archive')
    need(len({x['project'] for x in c})==len(c)==22,'projects')
    need(Counter(x['source'] for x in c)==Counter({r['key']:int(r['udon_rows']) for r in parts if int(r['udon_rows'])}),'office')
    def amount(r):
        return int(r['contract_satang'])
    for x in c:
        need(0<int(x['record'])<=int(src[x['source']]['records']) and amount(x)>0 and x['district']=='Mueang Udon Thani',x['project'])
        need(date(2021,10,1)<=date.fromisoformat(x['signed'])<=date(2022,9,30) and date.fromisoformat(x['signed'])<=date.fromisoformat(x['listed_end']),'date')
        if x['item']:
            need(src[x['project']+'_contract']['locator']==x['act_state'] and x['kind']=='goods','cross-check')
    periods=sorted(set(x['period'] for x in a))
    need(periods==['%04d-%02d'%(i//12,i%12+1) for i in range(2022*12+3,2026*12+10) if i!=2025*12+9],'periods')
    need(sum(int(src[t]['records']) for t in periods)==6373,'account rows')
    ledger={}
    for x in a:
        key=(x['period'],x['gl'])
        fields=[x[k+'_satang'] for k in ['opening','debit','credit','closing']]
        need(key not in ledger,key)
        if not x['page']:
            need(fields==['']*4,key)
            ledger[key]=None
            continue
        op,d,cr,cl=map(int,fields)
        need(op+d-cr==cl and min(d,cr)>=0,key)
        ledger[key]=(op,d,cr,cl)
    def gl(t,k):
        return ledger[t,str(k)]
    sep='2022-09'
    sub=[t for t in periods if t>=sep]
    obs=Counter()
    for t in sub:
        op,d,cr,cl=gl(t,1205020101)
        total=gl(t,'total')
        need(op==cl and d==cr==0 and (total[0]==0)==(total[-1]==0),t)
        obs[total[0]==0,op]+=1
    need(obs=={(True,4014363794):22,(False,1035000000):27},'report scope')
    need(gl('2022-07','total')[0]==gl('2022-07','total')[-1]==0 and gl('2022-07',1205020101)[0]==3192703550,'earlier control')
    need(gl(sep,'total')[-1]-gl('2022-10','total')[0]==gl(sep,1211010101)[-1]==1359088593,'year boundary')
    need(gl('2022-10',1211010101) is None and gl('2022-11',1211010101) is None and gl('2022-12',1211010101)==(0,0,0,0),'missing versus zero')
    need(gl('2025-04',1211010101)==(29910400,45207270,75117670,0) and gl('2025-04',1205030101)==(0,75117670,0,75117670),'other-use building')
    items={x['signed'][:7]:amount(x) for x in c if x['item']}
    need(items=={'2022-04':1550000,'2022-07':1470000,sep:1200000},'item dates')
    for t,price in items.items():
        need(gl(t,1206010101)[1:3]==(price if t=='2022-04' else 0,0),t)
        v=0 if t=='2022-07' else price
        need(gl(t,1206010102)==(0,v,v,0),t)
    target=gl(sep,1206160101)[0]
    need(gl('2022-08',1206160101)[3]==0 and gl(sep,1206160101)==(34068000,0,34068000,0),'other equipment')
    need(target+gl(sep,1211010102)[2]==gl(sep,1211010101)[1]==204408000,'construction debit')
    for k,n in [('in_early_match',0),('in_late_match',3)]:
        group=[x for x in c if x[k]=='1']
        need(sum(map(amount,group))==target and Counter(x['kind'] for x in group)=={'goods':12,'service':5},k)
        need(sum(x['signed'][:7]==sep for x in group)==n and all(x in group for x in c if x['item']=='shredder'),k)
    before=[r for r in c if r['signed'][:7]<sep]
    scopes={'all':c,'goods':[r for r in c if r['kind']=='goods'],'before_september':before,
            'before_september_without_shredder':[r for r in before if r['item']!='shredder'],
            'signed_aug_sep':[r for r in c if r['signed'][:7] in ['2022-08',sep]]}
    def sums(rows):
        values=[0]
        for x in rows:
            values.extend([v+amount(x) for v in values])
        return Counter(values)
    results=[]
    for label,rows in scopes.items():
        l=sums(rows[::2])
        r=sums(rows[1::2])
        keys=sorted(r)
        for ref in [target,items['2022-04'],items['2022-07'],items[sep]]:
            matches=sum(count*r[ref-x] for x,count in l.items())
            best=0
            for x in l:
                i=bisect.bisect_left(keys,ref-x)
                for y in keys[max(0,i-1):i+1]:
                    best=min(best,x+y,key=lambda v:(abs(v-ref),v))
            results.append([label,len(rows),sum(map(amount,rows)),1<<len(rows),ref,matches,best,best-ref])
    need([[str(x) for x in r] for r in results]==[list(x.values()) for x in tests],'subsets')
    return True
if __name__=='__main__':
    from pathlib import Path
    p=Path(__file__).resolve().parent
    print(verify_amounts33(p if (p/'amount_tests33.csv').exists() else p/'data'))

"""Offline ACT and e-GP company lookup tests. Only the standard library is needed."""
def verify_filings33(base):
    from pathlib import Path
    import csv,hashlib,re,datetime
    def need(ok,reason):
        if not ok:raise ValueError('Company comparison, '+reason)
    def table(name,digest):
        p=Path(base)/(name+'.csv')
        need(hashlib.sha256(p.read_bytes()).hexdigest()==digest,name+' digest')
        with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
    filing_controls33=table('filing_controls33','98aafebe0af785a9844ec707ec66468531010c170ae12fa141bda62598550ab4')
    filing_forms33=table('filing_forms33','1c17d611c7c59db92eca3111721ffebfa9d837c66a54d9824e84ed5f7106cd21')
    filing_lookup33=table('filing_lookup33','48868da44ad69a96413d90d8429d2225e1e105840b525fe3bf6e473a340506cb')
    filing_sources33=table('filing_sources33','dbd7280b48cb2688c02a5d5b03b528062a14f8afd55d8138effee9a7096d75b8')
    sa='62087576777'
    to='66037298094'
    src={x['source']:x for x in filing_sources33}
    need(len(src)==18 and len({x['sha256']for x in src.values()})==18,'source count')
    companies=[src['company'+str(i)]for i in range(14)]
    for i,r in enumerate(companies):
        need(r['object_name']=='act_company_split_'+str(i)+'.csv' and int(r['records'])>0,'split')
        need(r['url'].startswith('https://storage.googleapis.com/act_opendata/opendata/master_data/ds_002/001/company/'+r['object_name']+'?generation='),'source')
        need(datetime.date.fromisoformat(r['first_pull'])<=datetime.date.fromisoformat(r['last_pull']),'source dates')
    need(min(r['first_pull']for r in companies)=='2020-03-05'and max(r['last_pull']for r in companies)=='2023-02-10','pull range')
    def split(ref):
        m=re.fullmatch(r'S([0-9]+)R([1-9][0-9]*)',ref)
        need(m is not None,'record format')
        i,n=map(int,m.groups())
        need(i<len(companies)and n<=int(companies[i]['records']),'record range')
        return companies[i]
    look={(r['id'],r['offer']):r for r in filing_lookup33}
    need(set(look)=={(p,str(i)if i else'')for p,n in ((sa,8),(to,2))for i in range(n)},'project rows')
    offers=set()
    for (pid,n),r in look.items():
        need(r['role']==('offer'if n else'contract'),'role')
        k,a,q,b,f=[r[c+'_record']for c in ('printed_key','printed_label','qualification_key','qualification_label','filing_label')]
        for item in (k,a,q,b,f):
            if item not in ('','absent'):split(item)
        if n:
            need(k==a and k not in ('absent',''),'printed offer')
            offers.add(k)
        if pid==sa:
            need(b==(a if n else k)and q==('absent'if n in ('4','5')else b),'qualification record')
            need(f==(b if n in ('1','2','6','7')else 'absent'),'filing name')
        else:need(q==b==f=='','toner filing not compared')
    need(len(offers)==8,'distinct offer rows')
    form={(r['id'],r['form']):r for r in filing_forms33}
    for pid in (sa,to):
        contract=look[pid,'']
        for role in ('former','later'):
            r=form[pid,role]
            d=src[r['dbd_source']]
            need(d['records']=='1'and d['url'].startswith('https://opendata.dbd.go.th/'),'register source')
            need(r['dbd_status']==('converted'if role=='former'else'active'),'DBD status')
            if r['company_record']=='absent':
                need((pid,role)==(to,'later')and r['pulled']==r['act_status']==r['old_id']=='','missing row')
            else:
                t=split(r['company_record'])
                need(r['registered']<=r['pulled']and t['first_pull']<=r['pulled']<=t['last_pull'],'record date')
                need(r['act_status']=='active'and r['old_id']==('empty'if pid==sa else'unlinked'),'archive values')
        for col in ('printed_key','printed_label'):
            row,=[r for (p,role),r in form.items()if p==pid and r[col]=='1']
            need(row['company_record']==contract[col+'_record'],'seller lookup')
    need(look[sa,'']['printed_key_record']!=look[sa,'']['printed_label_record'],'split seller')
    need(look[to,'']['printed_key_record']==look[to,'']['printed_label_record']=='absent','late toner form')
    controls=filing_controls33
    def val(s,k,h=''):
        row,=[r for r in controls if (r['scope'],r['key_rule'],r['label_hits'])==(s,k,h)]
        return int(row['rows'])
    total=val('company','company_id')
    need(total==sum(int(r['records'])for r in companies)==185667,'row count')
    need(total==sum(int(r['rows'])*int(r['label_hits'])for r in controls if r['scope']=='literal_labels')+val('company','empty_label'),'literal multiplicities')
    need(val('company','nonempty_old_id')==34121,'old fields')
    Q=[r for r in controls if r['scope']=='qualifications']
    for r in controls:
        if r['key_absent']=='':continue
        a,b,c=[int(r['key_'+field])for field in ('agrees','differs','absent')]
        need(a+b+c==int(r['rows']),'partition')
        if r['key_rule']!='digits13':need(a==b==0,'nonmatching key')
        if r['label_hits']=='0':need(a==0,'no label found')
    need(sum(int(r['rows'])for r in Q)==37576,'typed rows')
    need(sum(int(r['rows'])for r in Q if r['key_rule']=='digits13')==12182,'13 digits')
    need(val('qualifications','digits13','1')==8725+185+5,'single labels')
    multiple=sum(int(r['rows'])for r in controls if r['scope']=='multiple13')
    need(multiple==29 and val('multiple13','shared_2','2')==5,'literal labels with multiple 13-digit keys')
    return dict(filing_sources33=len(filing_sources33),filing_lookup33=len(filing_lookup33),
                filing_forms33=len(filing_forms33),filing_controls33=len(filing_controls33))
if __name__=='__main__':
    from pathlib import Path
    print(verify_filings33(Path(__file__).resolve().parent))

"""Count labelled subsets of exact contract amounts, with optional disjoint-use and class controls."""
def sums33(records, target):
    # Split at the midpoint. Keep every mask, including duplicate totals.
    from collections import defaultdict
    n=len(records)
    def inner(l,r):
        out=[(0,0)]
        for i in range(l,r):
            v=int(records[i]['contract_satang'])
            out += [(t+v,mask | (1<<i))for t,mask in out if t+v<=target]
        return out
    freq=defaultdict(list)
    for t,m in inner(0,n//2):freq[t].append(m)
    return [m|j for t,m in inner(n//2,n)for j in freq.get(target-t,[])]
def coefficients33(records,targets):
    # Count each whole-baht sum in an independent (n+1)-bit block.
    from collections import Counter
    n=len(records);width=n+1;bits=1;cap=(max(targets)//100+1)*width
    mask=(1<<cap)-1
    frac=[0]
    for r in records:
        k=int(r['contract_satang'])
        if k<=0:raise ValueError('nonpositive contract')
        if k%100:frac += [v+k for v in frac if v+k<=max(targets)]
        elif k<=max(targets):bits=(bits+(bits<<(width*(k//100))))&mask
    cnt=Counter(frac)
    return [sum(w*((bits>>(((t-s)//100)*width))&((1<<width)-1))for s,w in cnt.items()if t>=s and (t-s)%100==0)for t in targets]
def compare33(a,b):
    targets=[91378350,18220000,11880000,3287317]
    records=a+b
    signed=[x for x in records if x['signed'][:7]=='2019-09']
    window=[x for x in records if x['signed'][:7]=='2019-09' or x['listed_end'][:7]=='2019-10']
    end=[x for x in records if x['listed_end'][:7]=='2019-10']
    result=[]
    for scope,group in [('end_oct',end),('sep_or_end',window),('fy62',a),('through_nov',[x for x in records if x['signed']<'2019-12-01']),('two_files',records)]:
        nm=coefficients33(group,targets)
        gc=[x for x in group if x['kind']=='goods'];sc=[x for x in group if x['kind']=='service']
        u=coefficients33(gc,[targets[0]])[0];v=coefficients33(sc,[targets[1]])[0]
        joint=incl=''
        if len(group)<=38:
            e=sums33(group,targets[0]);f=sums33(group,targets[1])
            if (len(e),len(f))!=tuple(nm[:2]):raise ValueError('counts disagree')
            curtain=1<<next(i for i,r in enumerate(group)if r.get('id',r.get('project'))=='62097649964')
            joint=sum(not (m&n)for m in e for n in f)
            incl=sum(not(m&n)and bool(m&curtain)for m in e for n in f)
        result.append([scope,len(group),*nm,nm[0]*nm[1],joint,incl,len(gc),len(sc),u,v,u*v])
    return result


def jointstress33(records):
    """Optional complete two-vintage count without reusing a contract."""
    eq=91378350
    prices=[int(x['contract_satang'])for x in records]
    offset=[(0,0)];bulk=[]
    for i,x in enumerate(prices):
        if x%1000:offset += [(s+x,m|1<<i)for s,m in offset if x+s<=eq]
        else:bulk.append((x//1000,1<<i))
    width=len(bulk)+1;limit=(1<<((eq//1000+1)*width))-1;mask=(1<<width)-1
    terms=[((eq-v)//1000*width,m)for v,m in offset if (eq-v)%1000==0]
    # Enumerate service sets by decreasing price, pruning infeasible branches.
    order=sorted(range(len(prices)),key=lambda i:-prices[i])
    def generate(i,r,a):
        if r==0:yield a;return
        for j in range(i,len(order)):
            k=order[j]
            if prices[k]<=r:yield from generate(j+1,r-prices[k],a|1<<k)
    total=count=0
    for service in generate(0,18220000,0):
        p=1;count+=1
        for v,m in bulk:
            if not m&service:p=(p+(p<<(v*width)))&limit
        total+=sum((p>>b)&mask for b,m in terms if not m&service)
    return count,total

def verify_joint33(base,full=False):
    from pathlib import Path
    import csv,collections
    def read(n):return list(csv.DictReader((Path(base)/(n+'.csv')).open(encoding='utf-8-sig')))
    def check(ok,msg):
        if not ok:raise ValueError('Window audit '+msg)
    A=read('amount_contracts32');B=read('korat_contracts33')
    check((len(A),len(B),len({r.get('id',r.get('project'))for r in A+B}))==(35,30,65),'cohort')
    check(min(x['signed']for x in B)=='2019-11-15','first new signing')
    src=read('korat_sources33');v=[r for r in src if r['locator']=='CGD']
    check(len(v)==10 and sum(int(x['records'])for x in v)==4947686 and sum(int(x['retained'])for x in v)==30,'census')
    case=read('case_sources33')
    check(len(case)==31 and all(r['prior_digest']==r['observed_digest'] and r['outcome']=='identical'for r in case),'recheck')
    prior={r['id']+'-'+r['record_kind']:r for r in read('case_refresh')}
    check(len(prior)==27 and sum(z['key'] in prior and prior[z['key']]['current_digest']==z['observed_digest']for z in case)==27,'pinned')
    vals=read('korat_groups33')
    res=compare33(A,B)
    if full:
        m,d=jointstress33(A+B)
        check(m==res[-1][3] and d==int(vals[-1]['disjoint']),'stress')
    else:
        d=int(vals[-1]['disjoint'])
        check(0<d<res[-1][6],'stress bounds')
    res[-1][7]=d;res[-1][6]=''
    check([list(map(str,r))for r in res]==[list(x.values())for x in vals],'marginals')
    refs={'P'+x['source'].split('-')[1]+'R'+x['record']:x for x in A}
    e=read('equipment_sets32');s=read('service_sets33');w=read('joint_sets33')
    check(len(s)==10 and len({z['members']for z in s})==10,'services')
    for row in s:
        m=[refs[k]for k in row['members'].split()]
        check(len(m)==len(set(row['members'].split()))==int(row['contracts'])and sum(int(u['contract_satang'])for u in m)==18220000,'service value')
        check(int(row['service_only'])==all(r['kind']=='service'for r in m),'role')
    pairs=[]
    for x in e:
        for y in s:
            if not set(x['members'].split()).isdisjoint(y['members'].split()):continue
            appropriate=all(refs[k]['kind']=='goods' for k in x['members'].split()) and y['service_only']=='1'
            pairs.append([str(len(pairs)+1),x['combination'],y['combination'],x['curtains'],str(int(appropriate))])
    check(pairs==[list(r.values())for r in w]and len(w)==86 and sum(int(r['typed'])for r in w)==1,'disjoint pairs')
    print('PASS two dates, 65 labelled contracts, 10 service matches, 86 disjoint pairs, 31 public rechecks')
    if full:print('PASS full two-vintage stress comparison',d)
    else:print('The two-vintage joint count is digest-checked. To recompute run the optional portable check in the guide.')
if __name__=='__main__':
    from pathlib import Path
    verify_joint33(Path(__file__).resolve().parent)


"""Portable check of public Udon depreciation rows. Uses exact ratios, no external packages."""
def verify_amounts34(base):
    from datetime import date, timedelta
    from fractions import Fraction as F
    from pathlib import Path
    import csv, hashlib, io, re
    def require(cond, reason):
        if not cond:
            raise ValueError('amounts34 '+str(reason))
    def load(name,sha):
        b=(Path(base)/('amount_'+name+'34.csv')).read_bytes()
        require(hashlib.sha256(b).hexdigest()==sha,name)
        return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig')),strict=True))
    source=load('sources','404f0ccc73263695f743c86382b62cee501dc16b6957f7bdd5a27cee697a425a')
    detail=load('depreciation','17ba5657355fdd86feaead40ca5a66e34dd3a04950e6705f7601dc6aa7e16588')
    timing=load('timing','6a2596189156413e4d13ea0acba46bfdb0036c31b1c3b328c1b765d8fede386c')
    months=['%04d-%02d'%(j//12,j%12+1) for j in range(2022*12+3,2023*12+9)]
    require([r['key'] for r in source]==months+['a22','a23'],'source coverage')
    require(sum(int(r['locator'].split()[-2]) for r in source[:18])==2164,'account lines')
    require(all(r['url'].startswith(('https://www.excise.go.th/','https://webdev.excise.go.th/')) and
                re.fullmatch('[0-9a-f]{64}',r['sha256']) for r in source),'source inventory')
    require(len({r['sha256'] for r in source})==len({r['url'] for r in source})==20,'source uniqueness')
    require(len(detail)==306 and len(timing)==28,'row count')
    values={}
    for row in detail:
        key=row['period'],row['gl']
        require(key not in values,key)
        nums=[row[x+'_satang'] for x in ('opening','debit','credit','closing')]
        if not row['page']:
            require(nums==['']*4,key)
            values[key]=None
        else:
            a,b,c,d=map(int,nums)
            require(int(row['page'])>0 and a+b-c==d and min(b,c)>=0,key)
            values[key]=(a,b,c,d)
    classes={
        'residential':('1205010101','1205010103','5105010101'),
        'office':('1205020101','1205020103','5105010103'),
        'other_use':('1205030101','1205030103','5105010105'),
        'structures':('1205040101','1205040103','5105010107')}
    zero=[];reverse=[]
    for m in months:
        t=values[m,'total']
        if t[0]==t[-1]==0:zero.append(m)
        for cls,(g,a,e) in classes.items():
            gross,accum,expense=[values[m,k] for k in (g,a,e)]
            require(values[m,g[:-1]+'2'] is None,(m,cls,'clearing'))
            if gross is None:
                require(cls=='other_use' and accum is expense is None,(m,cls))
                continue
            require(gross[1:3]==(0,0) and accum is not None,(m,cls,'gross'))
            if expense is None:
                require(m=='2022-10' and accum[1:3]==(0,0),(m,cls,'expense absent'))
            else:
                require(accum[1:3]==(expense[2],expense[1]),(m,cls,'opposite sides'))
                if accum[1]:
                    reverse.append((m,cls,accum[1]))
    require(reverse==[('2022-04','office',216487155)],'debit accumulated')
    require(zero==['2022-07','2023-04','2023-07','2023-08','2023-09'],'signed totals')
    def nearest(num):
        x=abs(num)
        q=(2*x.numerator+x.denominator)//(2*x.denominator)
        return -q if num<0 else q
    def fixed(num):
        val=nearest(num*10000)
        return '%d.%04d'%divmod(val,10000)
    setups=[('apr_open',m,'opening') for m in zero[1:]]
    setups.extend((b,'2023-09','closing') for b in ('apr_open','may_open','apr_close'))
    expected=[]
    for baseline,m,edge in setups:
        ix=0 if edge=='opening' else 3
        elapsed=((date.fromisoformat(m+'-01') if ix==0 else date(2023,10,1))-date(2022,10,1)).days
        changes=[]
        for cls,(g,a,e) in classes.items():
            gross=values[m,g][ix]
            expense=values[m,e][ix]
            brought=-values[m,a][ix]-expense
            if cls=='other_use':
                require(all(values[k,j] is None for k in ['2022-04','2022-05','2022-07'] for j in (g,a)),'early absence')
                old_rate=F(0);old_gross=july=0
            else:
                old_gross=values['2022-07',g][0]
                july=-values['2022-07',a][0]
                b,idx,n={'apr_open':('2022-04',0,91),'may_open':('2022-05',0,61),'apr_close':('2022-04',3,61)}[baseline]
                require(old_gross==values[b,g][idx],(b,g))
                old_rate=F(july+values[b,a][idx],n)
            change=gross-old_gross
            changes.append(change)
            prior=brought-july-92*old_rate
            annual=(F(expense,elapsed)-old_rate)*365
            common=[baseline,m,edge,cls,gross,change,brought,expense,elapsed]
            if cls=='residential':
                require(change==0,'control')
                other=['','','','','unchanged_gross']
            elif baseline=='apr_close' and cls=='office':
                require(annual<=0 and prior<=0,'counterexample')
                other=['','','','','incompatible']
            else:
                require(annual>0 and prior>0 and change>0,(m,cls))
                age=365*prior/annual
                require(nearest(age)==11,(baseline,m,cls))
                start=date(2022,10,1)-timedelta(days=nearest(age))
                require(start==date(2022,9,20),'inclusive date')
                other=[fixed(age),start.isoformat(),fixed(change/annual),nearest(prior-11*annual/365),
                       'zero_if_absent' if cls=='other_use' else 'positive_change']
            expected.append(list(map(str,common+other)))
        require(changes==[0,821660244,66733287,363692711] and sum(changes)==1252086242,'conditional changes')
    require(expected==[list(row.values()) for row in timing],'timing comparison')
    return True

if __name__=='__main__':
    from pathlib import Path
    p=Path(__file__).resolve().parent
    print(verify_amounts34(p if (p/'amount_sources34.csv').is_file() else p/'data'))

"""Check published counts, row locators, source links and date comparisons offline."""
def verify_filings34(base):
    import csv, datetime, hashlib, re
    from pathlib import Path
    from collections import Counter
    def need(ok,reason):
        if not ok:raise ValueError('Filing dates, '+reason)
    def load(tag,digest):
        path=Path(base)/(tag+'.csv')
        need(hashlib.sha256(path.read_bytes()).hexdigest()==digest,tag+' digest')
        with path.open(encoding='utf-8',newline='')as f:return list(csv.DictReader(f))
    cases=load('filing_cases34','6e4f496c' '8e5afcf6' '5c4f5abc' 'c673ad98' 'b36843c3' 'a917832c' '887bc3bc' 'c80a73da')
    counts=load('filing_counts34','205e3a7a' '1bdc0041' '80eef432' '3422cde7' 'f4aa3604' '304954e3' '0302fbbb' '31137805')
    examples=load('filing_examples34','0a754750' '2061cb0f' 'a6f81034' 'c79f78e9' '3ac75223' 'ac641f7c' 'e7c70645' 'e851dbe2')
    sources=load('filing_sources34','a7d2b959' 'b341e252' '70fdddde' '9478ae86' '875ef74a' '40bdc7bd' 'e89d53e9' '694ed4d0')
    src={r['source']:r for r in sources}
    need(len(src)==len(sources)==len({r['sha256']for r in sources})==50,'source inventory')
    for r in sources:
        need(re.fullmatch('[0-9a-f]{64}',r['sha256'])and int(r['records'])>0 and r['url'].startswith('https://'),'source fields')
    need(sum(int(src['act_S'+str(i)]['records'])for i in range(14))==185667,'ACT size')
    def locate(t,role):
        m=re.fullmatch(r'(S[0-9]+)R([1-9][0-9]*)',t)
        need(m is not None,'locator')
        ref=role+'_'+m[1]
        need(ref in src and int(m[2])<=int(src[ref]['records']),'row range')
        return m[1][1:]
    def gap(a,b):
        d=datetime.date.fromisoformat
        return (d(a)-d(b)).days
    byyear=Counter()
    ids=set()
    refs={}
    for x in cases+examples:
        pid=x['id']
        need(re.fullmatch('[0-9]{11}',pid) and pid not in ids,'project')
        ids.add(pid)
        fy=locate(x['annual_record'],'annual')
        need(src['dga_'+pid]['url'].endswith('?project_id='+pid+'&year='+fy),'detail source')
        if 'company_record' in x:
            byyear[fy]+=1
            t=x['company_record']
            locate(t,'act')
            need('dbd_'+t in src,'registration source')
            pair=x['act_registered'],x['dbd_registered']
            need(refs.setdefault(t,pair)==pair,'registration consistency')
            for org in ('act','dbd'):
                need(gap(x[org+'_registered'],x['signed'])==int(x[org+'_days'])>0,'lag')
            for org in ('dga','dbd'):
                for field in ('key','label'):need(x[org+'_'+field+'_match']=='1','exact comparison')
            need(int(x['act_keys_in_display'])>1,'display overlap')
            continue
        need('opening_'+pid in src and 'report_'+pid in src,'case evidence')
        need(x['receipt_link']=='unverified'and x['annual_label']==x['dga_key_and_label']==x['print_key'],'case roles')
        for col in ('former_company','later_company'):
            if x[col]!='absent':locate(x[col],'act')
        for c in ('filing','signing'):
            need(gap(x['later_registered'],x['filing_day'if c=='filing'else'signed'])==int(x['days_from_'+c]),'case days')
    need(len(cases)==2 and len(examples)==15 and len(refs)==8,'panel')
    need(sum(a!=b for a,b in refs.values())==1 and refs['S6R1995']==('2020-09-09','2020-09-10'),'date disagreement')
    need(sum(r['company_record']=='S4R3989'for r in examples)==8,'related records')
    days=[int(r['dbd_days'])for r in examples]
    need((min(days),max(days))==(7,44),'range')
    a,b=cases
    need(a['id']=='62087576777' and a['print_key']=='former' and a['print_label']=='later' and a['days_from_signing']=='55' and a['act_keys_in_display']=='378','Sa Kaeo')
    need(b['id']=='66037298094' and b['print_key']==b['print_label']=='later' and b['later_company']=='absent' and b['days_from_filing']=='2' and b['act_keys_in_display']=='0','toner')
    need([x['fy']for x in counts]==['2562','2563','2566'],'years')
    for x in counts:
        y=x['fy']
        need(x['part']=='1' and src['annual_S'+y]['records']==x['records'],'annual file')
        need(int(x['records'])>=int(x['display_e11'])>=int(x['one_literal_match']),'screen')
        need(int(x['one_literal_match'])==sum(int(x[c])for c in ('no_registration','display_differs','compared')),'partition')
        need(int(x['registered_after'])==byyear[y],'flagged cases')
    need(sum(int(x['compared'])for x in counts)==972813,'comparisons')
    return dict(filing_cases34=len(cases),filing_counts34=len(counts),filing_examples34=len(examples),filing_sources34=len(sources))

if __name__=='__main__':
    from pathlib import Path
    print(verify_filings34(Path(__file__).resolve().parent))

"""Portable Khorat ledger comparisons. Monetary inputs and residuals in integer satang."""
def derive34(assets,bua=979540317,dga=988133000,phimai=633248100):
    from fractions import Fraction as F
    from datetime import date,timedelta
    from decimal import Decimal,localcontext,ROUND_HALF_UP
    def show(x):
        with localcontext()as c:
            c.prec=35
            return str((Decimal(x.numerator)/x.denominator).quantize(Decimal('0.0001'),rounding=ROUND_HALF_UP))
    def q(t,g):
        return table[t,str(g)]
    table={(r['period'],r['gl']):[int(r[f+'_satang'])for f in ('opening','debit','credit','closing')] for r in assets}
    labels=['office','other','structures','equipment','electrical']
    gl=['120502','120503','120504','120601','120603']
    life=[40,40,25,12,10]
    months=sorted({t for t,g in table if t>='2019-10'})
    may='2020-05'
    rows=[]
    for t in months:
        opening,d,c,close=q(t,1211010101)
        gross=sum(q(t,x+'0101')[1]for x in gl)
        reversals=sum(q(t,x+'0101')[2]for x in gl)
        rows.append([t,opening,d,c,close,gross,reversals,gross-reversals,gross-c,'exact' if c and gross==c else 'no_credit' if not c else 'different'])
    trans=[]
    for i,g in enumerate(gl):
        o,d,c,e=q(may,g+'0101')
        trans.append([labels[i],g+'0101',o,d,c,d-c,e,life[i]])
    G=sum(x[3]for x in trans)
    totals=[]
    for role,amount in [('printed',bua),('service',dga)]:
        for shift in [0,520000,8592683]:
            totals.append([role,amount,phimai,shift,phimai-shift,amount+phimai-shift,G,G-amount-phimai+shift])
    timings=[]
    for i,g in enumerate(gl):
        K=g+'0103'
        M=q(may,K)[2];J=q('2020-06',K)[2]
        for baseline,t,d in [('apr','2020-04',30),('mar','2020-03',31),('feb','2020-02',29)]:
            a=q(t,K)[2]
            A=F(a,d);L=F(J,30)-A
            delta=M-31*A
            price=trans[i][3]
            eq_days=delta/L if L>0 else None
            age=round(eq_days)if eq_days is not None else None
            when=(date(2020,6,1)-timedelta(days=age)).isoformat()if age and 0<age<400 else ''
            model=F(price*30,366*life[i])
            tag=['gross_only','gross_only','structures_credit','equipment_movement','gross_only'][i]
            timings.append([labels[i],baseline,t,d,a,M,J,show(30*L),show(model),show(30*L-model),show(eq_days)if eq_days is not None else '',when,show(delta-229*L),show(delta-224*L),tag])
    tests=[]
    for basis in ['apr','mar','feb']:
        for method in ['rate_change','gross_life']:
            for lag in [0,1,2,3,4,5,6,7,15,30]:
                # Each class can be split. Each project's charge age is allowed to
                # fall anywhere in [delivery age - lag, delivery age], continuously.
                lo=hi=0;bad=[]
                for i,g in enumerate(gl):
                    amount=trans[i][3]
                    if i in (2,3):
                        hi+=amount;continue
                    r=timings[3*i+['apr','mar','feb'].index(basis)]
                    base=F(r[4],r[3])
                    slope=(F(r[6],30)-base if method=='rate_change' else F(amount,life[i]*366))
                    if slope<=0:bad.append(labels[i]);continue
                    t=(r[5]-31*base)/slope
                    # A nearest-day sensitivity interval of +/- 0.5 day.
                    import math
                    l=max(0,math.ceil(amount*(t-F(1,2)-229)/51))
                    u=min(amount,math.floor(amount*(t+F(1,2)+lag-229)/51))
                    if l>u:bad.append(labels[i])
                    lo+=l;hi+=u
                tests.append([basis,method,lag,lo if not bad else '',hi if not bad else '',int(not bad and lo<=phimai<=hi),' '.join(bad)or'none'])
    return rows,trans,totals,timings,tests

def verify_korat34(base):
    from pathlib import Path
    import csv
    def read(k):return list(csv.DictReader(open(Path(base)/(k+'.csv'),encoding='utf-8-sig')))
    def check(ok,reason):
        if not ok:raise ValueError('Khorat: '+reason)
    a=read('korat_assets34')
    check(len(a)==12*19+15 and len({(r['period'],r['gl'])for r in a})==len(a),'asset coverage')
    for r in a:
        o,d,c,f=[int(r[x+'_satang'])for x in ('opening','debit','credit','closing')]
        check(min(d,c)>=0 and o+d-c==f,'trial balance')
    p={r['id']:r for r in read('progress')}
    check(p['61077369414']['delivered']=='2019-10-16' and p['61067298418']['delivered']=='2019-08-26','delivery dates')
    derived=derive34(a,int(p['61077369414']['contract_satang']),int(read('contract_fields')[0]['dga_precise_satang']),int(p['61067298418']['contract_satang']))
    for key,expected in zip(['korat_months34','korat_transfer34','korat_splits34','korat_timing34','korat_delays34'],derived):
        check([[str(v)for v in r]for r in expected]==[list(r.values())for r in read(key)],key)
    check([x[0]for x in derived[0]if x[-1]=='exact']==['2020-05'],'transfer')
    check(sum(z[3]for z in derived[1])==1612788417,'debits')
    check([x[2]for x in derived[4]if x[5]][:1]==[5],'sensitivity')
    T={(x['period'],x['gl']):x for x in a}
    def entry(m,g,x):return int(T[m,str(g)][x+'_satang'])
    check(entry('2019-10',1206010101,'opening')-entry('2019-09',1206010101,'closing')==entry('2019-09',1206010102,'closing')==520000,'fiscal boundary')
    for t,n in [('2020-05',520000),('2020-06',0)]:
        check(entry(t,1206010101,'credit')-entry(t,1206010101,'debit')+(43864000 if n else 0) -entry(t,5104030206,'debit')+entry(t,5104030206,'credit')==n,t)
    check(len(read('case_watch34'))==31 and all(x['prior_digest']==x['observed_digest']and x['outcome']=='identical'for x in read('case_watch34')),'rechecks')
    print('PASS 243 ledger lines, 12 monthly tests, five asset categories, 15 rate comparisons and 60 lag scenarios')
if __name__=='__main__':
    from pathlib import Path
    verify_korat34(Path(__file__).resolve().parent)


def verify35(root):
 import csv
 def read(name):
  with (root/(name+'.csv')).open()as f:return list(csv.DictReader(f))
 def need(x,why):
  if not x:raise ValueError(why)
 plans=read('plan_lines35');tot=read('plan_totals35');br=read('plan_bridge35')
 need([int(r['amount_satang']) for r in plans]==[173760000,695190000,340670000,1362670000],'provincial plans')
 need([r['key']for r in read('plan_sources35')]==[r['key']for r in plans] and len(tot)==2 and len(br)==12,'source alignment')
 stage={r['id']:r for r in read('stage_check')}
 for t in tot:
  a=stage[t['id']];f,g=[int(x['amount_satang'])for x in plans if x['branch']==t['branch']]
  need(f+g==int(t['planned_satang'])==int(a['budget_satang'])==int(t['project_satang']),'plan total')
  need(f*5-f-g==5*int(t['earlier_vs_fifth_satang']),'annual share check')
  z=int(a['printed_satang']);d=int(a['dga_satang'])
  need(g-z==int(t['later_minus_print_satang']),'second year residual')
  for r,v in zip([x for x in br if x['id']==t['id']],[f+g,g,f,int(a['card_satang']),d,z],strict=True):
   need(int(r['amount_satang'])==v and v-d==int(r['minus_service_satang'])and v-z==int(r['minus_print_satang']),'benchmark difference')
 need(3581407==int(read('carryover28')[0]['named_cut_satang'])==int(tot[1]['later_minus_print_satang']),'lapsed amount')
 need(int(tot[1]['dga_satang'])-int(tot[1]['last_satang'])==53879965,'unexplained difference')
 cases={r['id']:r for r in read('followup')}
 prices=read('price_fields35');need(len(prices)==4 and len(cases)==4,'case count')
 for x in prices:
  a=cases[x['id']];need(x['signed']==a['agreement_date'] and x['dga_satang']==a['dga_satang'] and x['printed_satang']==a['egp_satang'],'stage keys')
 src=read('case_watch35')
 need(len(src)==31 and all(x['prior_digest']==x['observed_digest']and x['outcome']=='identical'for x in src),'case sources')
 print('PASS four plan items, two project sums, twelve comparisons, four case references and 31 rechecks')
if __name__=='__main__':
 from pathlib import Path
 verify35(Path(__file__).resolve().parent)

"""Validate the released source and timeline tables offline with standard Python."""
def verify_filings35(base):
    import csv, hashlib, io, re
    from datetime import date
    from pathlib import Path
    from urllib.parse import urlsplit
    def need(v,r):
        if not v:raise ValueError('Filing history, '+r)
    def load(tag,digest):
        b=(Path(base)/('filing_'+tag+'35.csv')).read_bytes()
        need(hashlib.sha256(b).hexdigest()==digest,tag+' digest')
        return list(csv.DictReader(io.StringIO(b.decode('utf-8'),newline=''),strict=True))
    a='62087576777'
    b='66037298094'
    g=load('guides','93f6e789' '3b71eac2' '6a3a458d' 'd9a2efe2' 'a5329860' '2b0ba0e8' '5c914ed6' 'e961706b')
    e=load('events','d978787e' 'e07bfed2' 'e04cc56b' 'caf6a58b' '490e4eb0' 'e64f0c99' '0aabe1a1' '921923f3')
    t=load('tests','1f046dfe' '861802b8' '2b4eca66' 'dad4dcd3' 'f0f742f0' 'd242cb5c' 'e9290872' 'f6e9c7d7')
    m={r['source']:r for r in g}
    h={r['id']:r for r in e}
    tests={(r['id'],r['source']):r for r in t}
    need(set(m)=={'guide22','guide23','example23','award'+a,'award'+b} and len(g)==5,'source coverage')
    need(len(e)==2 and set(h)=={a,b} and len(t)==8,'case coverage')
    need(set(tests)=={(p,s) for p in (a,b)for s in ('guide22','guide23','example23','award'+p)},'paired tests')
    need(len({r['sha256']for r in g})==5,'source uniqueness')
    for r in g:
        u=urlsplit(r['url'])
        need(u.scheme=='https' and u.netloc in {'www.gfmis.go.th','www.excise.go.th','archive.saraburipao.go.th'} and not u.query and not u.fragment and u.path.endswith('.pdf'),'PDF source')
        need(re.fullmatch(r'[0-9a-f]{64}',r['sha256']) and all(1<=int(n)<=int(r['pages']) for n in re.findall(r'p\. (\d+)',r['locator'])),'digest or page')
    for p,r in h.items():
        f,c,w,s=[date.fromisoformat(r[k])for k in ('filing','registered','award','signed')]
        need(f<w<s and (f<w<s<c if p==a else f<c<w<s),'date order')
        need(r['registration_window']==('after_signing' if p==a else 'between_filing_and_award'),'registration window')
        need(r['award_label']=='former' and r['print_key']==r['dga_key']==('former' if p==a else 'later') and r['print_label']=='later','record fields')
        need(r['receipt_link']==r['case_form_002']=='unverified','missing evidence')
        need(date.fromisoformat(m['award'+p]['metadata_day'])>=w and date.fromisoformat(m['guide23']['metadata_day'])>s,'metadata')
        need(tests[p,'guide23']['branch']==('after_signing' if p==a else 'before_signing'),'conditional test')
    need(h[a]['registered']<m['guide22']['metadata_day']<h[b]['filing'],'edition order')
    amended,requested=[date.fromisoformat(d) for d in re.findall(r'\d{4}-\d{2}-\d{2}',m['example23']['locator'])]
    need(requested<amended<date.fromisoformat(m['example23']['metadata_day']),'comparator chronology')
    return {'source_documents':len(g),'case_events':len(e),'case_tests':len(t)}
if __name__=='__main__':
    from pathlib import Path
    here=Path(__file__).resolve().parent
    print(verify_filings35(here if (here/'filing_guides35.csv').is_file() else here/'data'))

def verify36(path):
 import csv
 def read(s):
  with (path/(s+'.csv')).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
 def rule(c,k):
  if not c:raise ValueError(k)
 fields=read('finance_sources36')
 rule(len(fields)==5 and fields[1]['title'].startswith('Draft'),'document roles')
 a=read('transfer_items36');c=read('transfer_checks36');d=read('deposits36');r=read('funding_tests36')
 rule((len(a),len(c),len(d),len(r))==(8,5,12,7),'scope')
 for w in c:
  t=sum(int(x['amount_satang'])for x in a if w['label'] in (x['group_name'],'department'))
  rule(t==int(w['annual_satang'])==int(w['draft_satang'])and (not w['act_satang']or t==int(w['act_satang']))and w['project_entry']=='unverified','transfer levels')
 rule(int(c[-1]['annual_satang'])==4805470000,'department total')
 rule(len([x for x in d[:-1] if x['first_satang']!=x['next_satang']])==3,'deposit labels')
 for x in d:rule(int(x['first_satang'])-int(x['next_satang'])==int(x['first_minus_next_satang']),'fund comparison')
 for col,v in [('first_satang',46),('next_satang',0)]:
  rule(sum(int(x[col])for x in d[:-1])-int(d[-1][col])==v,'preserve printed totals')
 rule(int(d[-1]['first_minus_next_satang'])==1327913213 and int(d[0]['first_minus_next_satang'])==10249464,'same-date differences')
 rule([int(x['left_satang'])-int(x['right_satang'])for x in r]==[int(x['difference_satang'])for x in r]==[0,46,1656781,340670000,1362670000,53879965,3581407],'funding checks')
 rule(r[3]['difference_satang']==a[2]['amount_satang']==read('plan_totals35')[1]['first_satang'],'plan match')
 rule(int(r[-1]['difference_satang'])+int(r[-2]['difference_satang'])==int(next(x['balance_satang'] for x in read('followup')if x['id']=='63107292670')),'contract gap')
 w=read('case_watch36')
 rule(len(w)==31 and all(x['outcome']=='identical'and x['prior_digest']==x['observed_digest']for x in w),'earlier records')
 print('PASS 8 transfer lines, 5 aggregates, 11 numerical deposit pairs, 7 comparisons and 31 rechecks')
if __name__=='__main__':
 from pathlib import Path
 verify36(Path(__file__).resolve().parent)

"""Offline consistency checks for the public monthly-report and conversion tables."""
import csv, hashlib, io, re
from pathlib import Path
from urllib.parse import urlparse
BASE = Path(__file__).resolve().parent
if not (BASE / 'filing_sources36.csv').exists():
    BASE = BASE / 'data'

def require(ok, label):
    if not ok:
        raise ValueError(label)

def table(stem, key, count, digest):
    path = BASE / ('filing_' + stem + '36.csv')
    data = path.read_bytes()
    rows = list(csv.DictReader(io.StringIO(data.decode('utf-8')), strict=True))
    require(len(rows) == count, stem + ' row count')
    for row in rows:
        require(None not in row and all(v and v.strip() for v in row.values()), stem + ' missing cell')
        require(all(not v.startswith(('=', '+', '-', '@')) for v in row.values()), stem + ' formula')
        require(all(not re.search(r'\d{12,}|@', v) for k,v in row.items() if k not in ('public_url','sha256')), stem + ' unexpected identifier')
    index = {r[key]: r for r in rows}
    require(len(index) == count, stem + ' duplicate key')
    require(hashlib.sha256(data).hexdigest() == digest, stem + ' changed bytes')
    return index

def main():
    sources = table('sources','source_key',5,'0867d5b4957d5d3eeac034c67f0078fdad4d40e36e92b0f6ae2b5fff9089cd95')
    facts = table('evidence','evidence_key',9,'061d79d7de1411fae4d46f1d03ddff6a705c7118b6ea5416009ea506083eaa1e')
    tests = table('tests','test_key',9,'64eb5c5dd41c38812aafd5cd09215c01f859dca9d086c5c8ea9390a635873af1')
    require(set(sources) == {r['source_key'] for r in facts.values()}, 'source coverage')
    require(set(facts) == {r['evidence_key'] for r in tests.values()}, 'test coverage')
    for source in sources.values():
        url = urlparse(source['public_url'])
        require(url.scheme == 'https' and url.netloc in {'acfs-backend.acfs.go.th','finance.psru.ac.th','www.excise.go.th'}, 'source origin')
        require(re.fullmatch('[0-9a-f]{64}', source['sha256']) and int(source['byte_count']) > 0, 'source digest or size')
    for k, row in facts.items():
        pid = '62087576777' if k in ('after','ordering','archive','placeholder') else '66037298094'
        test = tests['check_'+k]
        require(test['evidence_key'] == k and test['project_id'] == pid == row['project_id'], 'case link '+k)
    print('Filing checks passed for 5 public sources, 9 findings and 9 tests. Neither receipt link is verified.')

if __name__ == '__main__':
    main()

def verify37(root):
 import csv
 def read(k):
  with (root/(k+'.csv')).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
 def need(b,n):
  if not b:raise ValueError(n)
 sources=read('book_sources37')
 lines=read('book_lines37')
 checks=read('book_checks37')
 paths=read('budget_paths37')
 prices=read('price_checks37')
 need(list(map(len,[sources,lines,checks,paths,prices]))==[6,24,4,3,4],'table scope')
 need({r['book'] for r in lines}=={r['key']for r in sources},'volume keys')
 for row in checks:
  part=[x for x in lines if x['book']==row['book']]
  need(len(part)==int(row['items'])and sum(int(x['amount_satang'])for x in part)==int(row['total_satang'])==int(row['printed_satang']),'book reconciliation')
  need(not any(x['location']=='Bua Yai' for x in part),'no spurious budget match')
 for r in lines:
  if r['combined_satang']:need(int(r['first_satang'])+int(r['second_satang'])==int(r['combined_satang']),'annual composition')
 stage={x['id']:x for x in read('stage_check')}
 for r in prices:
  e=stage[r['id']]
  need(int(r['dga_satang'])-int(r['printed_satang'])==int(r['difference_satang']) and (e['budget_satang'],e['dga_satang'],e['printed_satang'])==(r['project_satang'],r['dga_satang'],r['printed_satang']),'different fields')
 t={r['key']:int(r['amount_satang']) for r in read('transfer_items36')}
 for a in paths:
  s={x['book']:x for x in lines if x['location']==a['location']}
  need(len(s)==4 and len({s[x]['combined_satang']for x in ['R63','D63','D64']})==1,'scope and edition')
  need(int(a['proposed_second_satang'])-int(a['last_satang'])==int(a['revision_satang'])==int(s['D64']['combined_satang'])-int(s['R64']['combined_satang']),'book revision')
  need(t[a['location'].lower().replace(' ','_')]==int(a['transfer_proposal_satang'])==int(a['combined_satang'])-int(a['conditional_satang']),'conditional estimate')
  if a['id']:need(int(stage[a['id']]['dga_satang'])-int(a['conditional_satang'])==int(a['residual_satang']),'residual')
  else:need(a['location']=='Nan' and not a['residual_satang'] and not a['service_satang'],'missing preserved')
 need(sum(int(r['revision_satang'])for r in paths)==607490000 and sum(int(r['transfer_proposal_satang'])for r in paths)==596470000,'comparison total')
 w=read('case_watch37')
 need(len(w)==31 and all(x['outcome']=='identical'and x['observed_digest']==x['prior_digest']for x in w),'case checks')
 print('PASS 6 budget books, 24 item readings, 4 subtotals, 3 comparisons, 4 prices, 31 rechecks')
if __name__=='__main__':
 from pathlib import Path
 verify37(Path(__file__).resolve().parent)

"""Check minimized v15.37 filing exhibits offline, under Python -BO or normal mode."""
import csv, hashlib, io, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from datetime import date
P1='62087576777'
P2='66037298094'
SCHEMA={
    'sources':('source_key source_role public_url sha256 byte_count locator scope',7,'48238b919abffc7a38d64a0b9438d20474956902d96dcbd0fe5df00c84259582'),
    'evidence':('evidence_key source_key project_id locator observed interpretation limit',12,'8445a8196dee82e696fe3863d3a8d9925b3f243ecb2d3b42ad39aa24e2303fea'),
    'tests':('test_key project_id evidence_key test_description outcome missing_record',12,'34c90a62583a666c537f494ce69e6453c6217bed476da26389ce43e1e33133b2')
}
def require(condition,label):
    if not condition: raise ValueError(label)
def table(root,stem):
    fields,n,digest=SCHEMA[stem]
    b=(root/('filing_'+stem+'37.csv')).read_bytes()
    reader=csv.DictReader(io.StringIO(b.decode('utf-8')),strict=True)
    require(reader.fieldnames==fields.split(),stem+' columns')
    index={}
    for r in reader:
        require(None not in r and all(v and v.strip()==v for v in r.values()),stem+' missing cell')
        require(all(not v.startswith(('=','+','-','@')) for v in r.values()),stem+' formula')
        require(all(not re.search(r'\d{12,}|@', v) for k,v in r.items() if k not in ('public_url','sha256')),stem+' unexpected identifier')
        key=r[reader.fieldnames[0]]
        require(key not in index,stem+' duplicate key')
        index[key]=r
    require(len(index)==n,stem+' row count')
    require(hashlib.sha256(b).hexdigest()==digest,stem+' bytes')
    return index
def main(path=None):
    root=Path(path) if path else Path(__file__).resolve().parent
    if not (root/'filing_sources37.csv').is_file() and (root/'data').is_dir():
        root=root/'data'
    sources,ev,tests=[table(root,k) for k in ('sources','evidence','tests')]
    require(set(sources)=={v['source_key'] for v in ev.values()},'source coverage')
    require(set(ev)=={v['evidence_key'] for v in tests.values()},'test coverage')
    for k,s in sources.items():
        if k=='issuer':
            require(s['public_url']=='https://market.sec.or.th/public/idisc/th/Product/Filing','issuer URL protection')
        else:
            u=urlsplit(s['public_url'])
            require(u.scheme=='https' and u.netloc in {'infocenter.oic.go.th','www.dbd.go.th','www.excise.go.th','api-govspending.data.go.th'},'source origin')
        require(re.fullmatch('[0-9a-f]{64}',s['sha256']) and int(s['byte_count'])>0,'source metadata')
    docmap={'draft':'review','price':'review','order':'review','crossref':'registry','certificate':'sample',
            'approval':'issuer','conversion':'issuer','notice':'award','agreement':'contract','exclude':'issuer',
            'request':'support','status':'support'}
    for k,doc in docmap.items():
        pid=P1 if doc in {'review','registry','sample'} else P2
        t=tests['check_'+k]
        require(ev[k]['source_key']==doc and t['evidence_key']==k and t['project_id']==ev[k]['project_id']==pid,'case or source link')
    def day(k):
        value,=re.findall(r'\d{4}-\d{2}-\d{2}',ev[k]['observed'])
        return date.fromisoformat(value)
    filed=date(2023,5,10)
    require((filed-day('approval')).days==8 and (day('conversion')-filed).days==2,'event dates')
    require(day('conversion')<day('notice')<day('agreement')<day('exclude'),'document dates')
    print('Filing checks passed for 7 sources, 12 findings and 12 tests. Neither receipt link is verified.')

if __name__=='__main__':main()

def verify38(root):
 import csv
 def read(k):
  with (root/(k+'.csv')).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
 def need(x,n):
  if not x:raise ValueError(n)
 a=read('contract_prices38');m={r['id']:r for r in a};b=read('revised_checks38');p=read('bridge_checks38');o=read('offer_check38');s=read('contract_sources38')
 need([len(x)for x in [a,b,p,o,s]]==[8,5,20,5,18] and len(m)==8,'coverage')
 need(sum(r['act_satang']==r['dga_satang']for r in a)==7,'two sources')
 need(all(r['matched_key']==r['matched_reference']=='yes'for r in a),'local match flags')
 need([r['id']for r in a if r['utc_day']!=r['signed']]==['60127451436'],'time zone')
 books={(r['book'],r['location']):int(r['amount_satang'])for r in read('book_lines37')}
 need(set(r['location'] for r in b)==set(k[1]for k in books if k[0]=='R62'),'coverage of revised section')
 for r in b:
  x=books['R61',r['location']];y=books['R62',r['location']];c=m[r['id']]
  need(x+y==int(r['revised_satang']) and x==int(r['first_satang']) and y==int(r['second_satang']),'combine only once')
  for k in ['dga','act']:
   v=k+'_satang'
   need(r[v]==c[v]and x+y-int(c[v])==int(r['revised_minus_'+v]),'book comparison')
 need(sum(int(r['revised_minus_dga_satang'])==0 for r in b)==4 and sum(int(r['revised_minus_act_satang'])==0 for r in b)==3,'agreement counts')
 for r in a:
  j=r['id'];q={x['step']:int(x['amount_satang'])for x in p if x['id']==j}
  if not r['print_satang']:
   need(not q and not r['offer_satang']and not r['dga_minus_print_satang'],'missing value')
   continue
  need(len(q)==4 and all(v==int(r[k+'_satang'])for k,v in q.items()),'stages')
  need(q['offer']-q['dga']==int(r['offer_minus_dga_satang'])and q['dga']-q['print']==int(r['dga_minus_print_satang']),'differences')
  for x in p:
   if x['id']==j:
    for side in ['print','dga']:need(q[x['step']]-q[side]==int(x['minus_'+side+'_satang']),'bridge')
 narrow=[x for x in b if x['sensitivity']=='retain']
 need(len(narrow)==3 and all(sum(int(r['revised_minus_'+k+'_satang'])==0 for r in narrow)==2 for k in ['act','dga']),'location sensitivity')
 need([int(x['offer_satang'])for x in o if x['contract_party_key']=='match']==[1595000000],'selected quote')
 need(m['60127451436']['print_satang']==m['60127451436']['act_satang']=='1464887375','control print')
 for j,c,t in [('61077369414',25467000,8592683),('63107292670',2950035,57461372)]:
  need(int(m[j]['offer_minus_dga_satang'])==c and int(m[j]['dga_minus_print_satang'])==t,'targets remain distinct')
 w=read('case_watch38');need(len(w)==31 and all(x['outcome']=='identical' and x['observed_digest']==x['prior_digest']for x in w),'rechecked sources')
 print('PASS 8 comparisons, 5 budget pairs, 20 field checks, 5 quotations, 18 source references and 31 rechecks')
if __name__=='__main__':
 from pathlib import Path
 verify38(Path(__file__).resolve().parent)

"""Check minimized v15.38 filing exhibits offline, under Python -BO or normal mode."""
import csv, hashlib, io, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from datetime import date
P1='62087576777'
P2='66037298094'
SCHEMA={
    'sources': ('source_key source_role public_url sha256 byte_count locator scope', 6, '13ab96977c2c75c091a23efd7c078f5975376fb24388f75a6622db393a37208e'),
    'evidence': ('evidence_key source_key project_id locator observed interpretation limit', 14, '2978e33018d710e9dd25366faad74e8e2f6a09a333c1d05983d8a71104471546'),
    'tests': ('test_key project_id evidence_key test_description outcome missing_record', 14, 'd8548900d13a1aacb455fda0f93ee8d3f10abb957b08936cc2a20ac0f94abeab'),
}
def require(condition,label):
    if not condition: raise ValueError(label)
def table(root,stem):
    fields,n,digest=SCHEMA[stem]
    b=(root/('filing_'+stem+'38.csv')).read_bytes()
    reader=csv.DictReader(io.StringIO(b.decode('utf-8')),strict=True)
    require(reader.fieldnames==fields.split(),stem+' columns')
    index={}
    for r in reader:
        require(None not in r and all(v and v.strip()==v for v in r.values()),stem+' missing cell')
        require(all(not v.startswith(('=','+','-','@')) for v in r.values()),stem+' formula')
        require(all(not re.search(r'\d{12,}|@', v) for k,v in r.items() if k not in ('public_url','sha256')),stem+' unexpected identifier')
        key=r[reader.fieldnames[0]]
        require(key not in index,stem+' duplicate key')
        index[key]=r
    require(len(index)==n,stem+' row count')
    require(hashlib.sha256(b).hexdigest()==digest,stem+' bytes')
    return index
def main(path=None):
    root=Path(path) if path else Path(__file__).resolve().parent
    if not (root/'filing_sources38.csv').is_file() and (root/'data').is_dir():
        root=root/'data'
    sources,ev,tests=[table(root,k) for k in ('sources','evidence','tests')]
    require(set(sources)=={v['source_key'] for v in ev.values()},'source coverage')
    require(set(ev)=={v['evidence_key'] for v in tests.values()},'test coverage')
    for k,s in sources.items():
        u=urlsplit(s['public_url'])
        require(u.scheme=='https' and u.netloc in {'infocenter.oic.go.th','www.dgr.go.th','www.excise.go.th','dept.npru.ac.th'},'source origin')
        require(re.fullmatch('[0-9a-f]{64}',s['sha256']) and int(s['byte_count'])>0,'document metadata')
        if k in {'buyer','bulletin'}:
            require(u.path=='/infocenterportal.php' and 'portal only' in s['scope'],'portal disclosure')
    coverage={
        'housing':(P1,'parts inventory timing'),
        'buyer':(P1,'review repeat checkbox'),
        'toner':(P2,'copy'),
        'link':(P2,'option agency asof meeting'),
        'bulletin':(P2,'start'),
        'comparison':(P2,'screen print')
    }
    for doc,(pid,keys) in coverage.items():
        for k in keys.split():
            t=tests['check_'+k]
            require(ev[k]['source_key']==doc and t['evidence_key']==k and t['project_id']==ev[k]['project_id']==pid,'case or source link')
    def days(k,field='observed'):
        return [date.fromisoformat(d) for d in re.findall(r'\d{4}-\d{2}-\d{2}',ev[k][field])]
    first,=days('timing')
    second,=days('copy')
    issued,effective=days('option')
    reviewed,=days('start')
    reported,=days('asof','interpretation')
    meeting,asof=days('meeting')
    require(first<issued<effective==reviewed<second and (reported-second).days==2,'case dates')
    require(meeting<asof<issued,'illustration dates')
    print('Filing checks passed for 6 sources, 14 findings and 14 tests. Neither receipt link is verified.')
if __name__=='__main__': main()

def verify39(root):
 import csv
 def read(k):
  with (root/(k+'.csv')).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
 def need(x,n):
  if not x:raise ValueError(n)
 a=read('survey_prices39');p=read('survey_pages39');r=read('survey_reports39');u=read('survey_sources39');c=read('survey_checks39')
 m={x['id']:x for x in a};s={x['key']:x for x in u};w=read('case_watch39');q={x['id']:x for x in r};older={x['id']:x for x in read('report_check')}
 need([len(x)for x in [a,p,r,u,c,w,m,s,q]]==[21,17,10,87,4,31,21,87,10],'coverage')
 need([sum(int(x[f])for x in p)for f in ['returned','added','selected']]==[291,286,21],'page accounting')
 for x in a:
  k=x['id'];g=int(x['dga_satang']);v=int(x['act_satang'])
  need(g-v==int(x['delta_satang'])and x['source']in s and int(x['project_satang'])>=500000000,'pair')
  need(all(x['matched_'+z]=='True'for z in ['day','party','key']),'field alignment')
  need(all(k+'-'+z in s for z in ['dga','act','docs']),'service references')
  if k in q:
   y=q[k];b=int(y['print_satang']);o=int(y['offer_satang'])
   need([g-b,v-b,o-g]==[int(y[f+'_satang'])for f in ['dga_minus_print','act_minus_print','offer_minus_dga']],'amounts')
   if y['origin']=='index':
    need(y['sha256']==s[k+'-summary']['sha256'] and v==b and (v==g or o==g),'archive')
   else:
    need(y['sha256']==older[k]['report_sha256'] and str(b)==older[k]['contract_satang'] and str(o)==older[k]['award_satang'],'separate report')
  else:need(g==v,'unknown stratum')
 for x in c:
  z=[k for k in m if x['group']in ('all',q.get(k,{}).get('origin','unavailable'))]
  t=[q[k]for k in z if k in q]
  need([int(x[l])for l in ['compared','disagreements','reports','dga_different','act_different','absent']]==[len(z),sum(int(m[k]['delta_satang'])!=0 for k in z),len(t),sum(int(y['dga_minus_print_satang'])!=0 for y in t),sum(int(y['act_minus_print_satang'])!=0 for y in t),len(z)-len(t)],'strata')
 need(sorted(int(y['dga_minus_print_satang'])for y in r if y['origin']=='retained')==[0,8592683,57461372],'missing amendments')
 need(all(x['prior_digest']==x['observed_digest'] and x['outcome']=='identical'for x in w),'rechecks')
 pairs={(5+i.bit_count(),2+i.bit_count())for i in range(1<<11)}
 need(pairs=={(5+i,2+i)for i in range(12)}and all(a-b==3 for a,b in pairs),'paired bounds')
 print('PASS 2048 common-summary outcomes, 12 count pairs')
 print('PASS 17 search pages, 21 pairs, 10 contract summaries, 11 unknown, 31 rechecks')
if __name__=='__main__':
 from pathlib import Path
 verify39(Path(__file__).resolve().parent)
"""Check minimized v15.39 filing exhibits offline, under Python -BO or normal mode."""
import csv, hashlib, io, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from datetime import date
P1='62087576777'
P2='66037298094'
SCHEMA={
    'sources': ('source_key source_role public_url sha256 byte_count locator scope', 12, 'f1f4f71e266b3054274f2a23e9c2bd242238c37ebf454c933f6f471d794c8db2'),
    'evidence': ('evidence_key source_key project_id locator observed interpretation limit', 13, 'd58a4eb1f5fb7aa5fe9015b3a56a4b3431f992314ef2d5023588df88df931bfd'),
    'tests': ('test_key project_id evidence_key test_description outcome missing_record', 13, 'bbc8f049af55a6f889e517abc5f23d661e0a37b4f9fb2917a182ec887e5bf8f0'),
}
def require(condition,label):
    if not condition: raise ValueError(label)
def table(root,stem):
    fields,n,digest=SCHEMA[stem]
    b=(root/('filing_'+stem+'39.csv')).read_bytes()
    reader=csv.DictReader(io.StringIO(b.decode('utf-8')),strict=True)
    require(reader.fieldnames==fields.split(),stem+' columns')
    index={}
    for r in reader:
        require(None not in r and all(v and v.strip()==v for v in r.values()),stem+' missing cell')
        require(all(not v.startswith(('=','+','-','@')) for v in r.values()),stem+' formula')
        require(all(not re.search(r'\d{12,}|@', v) for k,v in r.items() if k not in ('public_url','sha256')),stem+' unexpected identifier')
        key=r[reader.fieldnames[0]]
        require(key not in index,stem+' duplicate key')
        index[key]=r
    require(len(index)==n,stem+' row count')
    require(hashlib.sha256(b).hexdigest()==digest,stem+' bytes')
    return index
def main(path=None):
    root=Path(path) if path else Path(__file__).resolve().parent
    if not (root/'filing_sources39.csv').is_file() and (root/'data').is_dir():
        root=root/'data'
    sources,ev,tests=[table(root,k) for k in ('sources','evidence','tests')]
    require(set(sources)=={v['source_key'] for v in ev.values()},'source coverage')
    require(set(ev)=={v['evidence_key'] for v in tests.values()},'test coverage')
    groups={
        'sa_former_page':(P1,'forward'),
        'sa_later_page':(P1,'reverse'),
        'sa_former':(P1,'partnership'),
        'sa_later':(P1,'company'),
        'sa_terms':(P1,'duration'),
        'sa_contract':(P1,'span'),
        'toner_former_page':(P2,'previous'),
        'toner_later_page':(P2,'return'),
        'toner_former':(P2,'old'),
        'toner_later':(P2,'new'),
        'toner_terms':(P2,'samples security'),
        'toner_contract':(P2,'signed')
    }
    require(set(groups)==set(sources),'source list')
    for key,(pid,items) in groups.items():
        s=sources[key]
        u=urlsplit(s['public_url'])
        require(u.scheme=='https' and not re.search(r'\d{12,}',s['public_url']),'URL')
        require(re.fullmatch('[0-9a-f]{64}',s['sha256']) and int(s['byte_count'])>0,'document metadata')
        if key.endswith('_page'):
            require(u.netloc=='www.dataforthai.com' and u.path=='/' and 'four indexed text lines' in s['scope'],'excerpt qualification')
        elif key.endswith('_contract'):
            require(u.netloc=='api-govspending.data.go.th' and pid in u.query,'DGA URL')
        elif key.endswith('_terms'):
            require(u.netloc=='www.excise.go.th' and u.path.endswith('.pdf'),'tender URL')
        else:
            require(u.netloc=='opendata.dbd.go.th' and 'Dataset portal only' in s['scope'],'DBD URL')
        for item in items.split():
            t=tests['check_'+item]
            require(ev[item]['source_key']==key and t['evidence_key']==item and t['project_id']==ev[item]['project_id']==pid,'case or source link')
    def days(k):
        return [date.fromisoformat(d) for d in re.findall(r'\d{4}-\d{2}-\d{2}',ev[k]['observed'])]
    older,=days('partnership')
    registered,=days('company')
    filed,=days('duration')
    signed,end=days('span')
    require(older<filed<signed<registered<end,'Sa Kaeo date order')
    require(((registered-filed).days,(registered-signed).days,(end-registered).days,(end-signed).days)==(69,55,38,93),'Sa Kaeo intervals')
    prior,=days('old')
    registered,=days('new')
    filed,samples=days('samples')
    security,=days('security')
    signed,=days('signed')
    require(prior<filed<samples==registered<security<signed,'toner date order')
    require(((samples-filed).days,(security-samples).days,(signed-registered).days)==(2,3,41),'toner intervals')
    print('Filing checks passed for 12 sources, 13 observations and 13 tests. Neither filing link is verified.')
if __name__=='__main__': main()

def verify40(root):
 import csv,datetime
 def rows(k):
  with (root/(k+'.csv')).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
 def need(x,name):
  if not x:raise ValueError(name)
 a,b,c,d,e,w=[rows(k+'40')for k in ('archive_files','archive_flow','precision','agreement','timing','case_watch')]
 pp={r['part'] for r in b};o={x['object_name']:x for x in rows('source_files')}
 need([len(x)for x in (a,b,c,d,e,w,pp)]==[8,4,40,4,4,31,4],'coverage')
 need(all(x['prior_digest']==x['observed_digest']and x['outcome']=='identical' for x in w),'source changes')
 for r in a:need(o[r['key']]['sha256']==r['sha256'] and r['part']in pp,'ACT files')
 parts={(x['part'],x['scope'],x['field']):x for x in c}
 fields='n whole same round_only ties_up ties_down above below'.split()
 for x in c:
  n,whole,s,r,u,l,g,t=[int(x[k]) for k in fields]
  need(n==whole==s+r+g+t and u<=r and l==0,'categories')
  part=x['part'];key=x['field'];sc=x['scope']
  if part=='all':
   for f in fields:need(int(x[f])==sum(int(parts[i,sc,key][f])for i in pp),'aggregation')
  if sc=='linked':
   for f in fields:need(int(x[f])==sum(int(parts[part,h,key][f])for h in ['same','different']),'field agreement')
 for r in b:
  need(int(r['documents'])==sum(int(r[v])for v in ['multiplicity','cardinality','unusable','unmatched','linked']),'flow')
  need(r['linked']==parts[r['part'],'linked','win']['n'] and r['unequal_fields']==parts[r['part'],'different','header']['n'],'linked records')
 need(sum(int(x['documents'])for x in b)==7557,'documents')
 for k,s,r,m in [('win',5159,505,209),('header',5061,502,310)]:
  y=parts['all','linked',k]
  need([int(y[f])for f in ['n','same','round_only','ties_up','smallest_outside_satang']]==[5873,s,r,41,10735]and int(y['above'])+int(y['below'])==m,'precision')
 z=parts['all','linked','win']
 need([int(z[v])for v in ('half_detail','fractional','half_even_disagreements')]==[43,617,25],'tie conditions')
 old={r['id']:r for r in rows('contract_fields')}
 for x in d:
  r=old[x['id']];price,detail,dga,printed=[int(r[f])for f in ('act_winner_satang','act_i0_satang','dga_precise_satang','print_satang')]
  need([int(x[f+'_satang'])for f in ('winner','detail','dga','print','nearest','winner_minus_detail','detail_minus_print','dga_minus_print')]==[price,detail,dga,printed,(detail+50)//100*100,price-detail,detail-printed,dga-printed],'bridge')
 for x in e:
  need(x['state']==old[x['id']]['act_i0_status'],'status')
  if x['pull_day_bangkok']:
   day=datetime.date.fromisoformat
   need((day(x['listed_end'])-day(x['pull_day_bangkok'])).days==int(x['to_listed_end_days'])==21,'time')
 print('PASS 7557 document rows, 5873 linked projects, 40 comparisons and 4 amount bridges')
if __name__=='__main__':
 from pathlib import Path
 verify40(Path(__file__).resolve().parent)
"""Check minimized v15.40 filing exhibits offline, under Python -BO or normal mode."""
import csv, hashlib, io, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from datetime import date
P1='62087576777'
P2='66037298094'
SCHEMA={
    'sources': ('source_key source_role public_url sha256 byte_count locator scope', 8, 'dbd0ff8babbbf18fe903c1873d3c2be0745f072f22759f2c84186a0bb8bda7c7'),
    'evidence': ('evidence_key source_key project_id locator observed interpretation limit', 13, '237ceb8bae9c715a98f13e79c0dc832b489cdc21abbe938da62b87cd5231501f'),
    'tests': ('test_key project_id evidence_key test_description outcome missing_record', 13, 'bc5ad519d23fba0dde221d07a163356bb6933210edd084839eb189650eaa7af9'),
}
def require(condition,label):
    if not condition: raise ValueError(label)
def table(root,stem):
    fields,n,digest=SCHEMA[stem]
    b=(root/('filing_'+stem+'40.csv')).read_bytes()
    reader=csv.DictReader(io.StringIO(b.decode('utf-8')),strict=True)
    require(reader.fieldnames==fields.split(),stem+' columns')
    index={}
    for r in reader:
        require(None not in r and all(v and v.strip()==v for v in r.values()),stem+' missing cell')
        require(all(not v.startswith(('=','+','-','@')) for v in r.values()),stem+' formula')
        require(all(not re.search(r'\d{12,}|@', v) for k,v in r.items() if k not in ('public_url','sha256')),stem+' unexpected identifier')
        key=r[reader.fieldnames[0]]
        require(key not in index,stem+' duplicate key')
        index[key]=r
    require(len(index)==n,stem+' row count')
    require(hashlib.sha256(b).hexdigest()==digest,stem+' bytes')
    return index
def main(path=None):
    root=Path(path) if path else Path(__file__).resolve().parent
    if not (root/'filing_sources40.csv').is_file() and (root/'data').is_dir():
        root=root/'data'
    sources,ev,tests=[table(root,k) for k in ('sources','evidence','tests')]
    require(set(sources)=={v['source_key'] for v in ev.values()},'source coverage')
    require(set(ev)=={v['evidence_key'] for v in tests.values()},'test coverage')
    groups={
        'gazette':('thapput.moph.go.th','record rank all','review return'),
        'checks':('wp.ocsb.go.th','citation','access'),
        'notice':('infocenter.oic.go.th','','printing'),
        'sa_start':('process5.gprocurement.go.th','count',''),
        'sa_end':('process5.gprocurement.go.th','rows',''),
        'toner_start':('process5.gprocurement.go.th','','total'),
        'toner_end':('process5.gprocurement.go.th','','pair'),
        'terms':('www.excise.go.th','','handover')
    }
    require(set(groups)==set(sources),'source list')
    for key,(host,a,b) in groups.items():
        s=sources[key]
        u=urlsplit(s['public_url'])
        require(u.scheme=='https' and u.netloc==host and not u.query,'source origin')
        require(re.fullmatch('[0-9a-f]{64}',s['sha256']) and int(s['byte_count'])>0,'document metadata')
        if host=='process5.gprocurement.go.th':
            require('Portal only' in s['scope'] and 'previously archived' in s['scope'],'archival scope')
        if key=='notice':
            require('OIC portal only' in s['scope'],'press release locator')
        for pid,items in ((P1,a),(P2,b)):
            for item in items.split():
                e=ev[item]
                t=tests['check_'+item]
                require(e['source_key']==key and t['evidence_key']==item and t['project_id']==e['project_id']==pid,'source or project link')
    def numbers(item,field='observed'):
        return tuple(map(int,re.findall(r'\b[0-9]+\b',ev[item][field])))
    for item,panel,expected in [('count','rows',(32,8)),('total','pair',(9,2))]:
        recipients,bids=numbers(item)
        first,offers,second,awards=numbers(panel)
        require((recipients,bids)==expected and (first,second)==(6,7),'opening or table scope')
        require(bids-offers==awards==1,'offer gap')
    cap,=numbers('rank')
    missing,bids=numbers('rank','interpretation')
    require(cap==3 and bids==numbers('count')[1] and bids-cap==missing==5,'rank bound')
    require('54(4)' in ev['citation']['observed'] and '55(4)' in ev['citation']['interpretation'],'audit cross-reference')
    require('separate equipment purchase' in ev['access']['limit'],'outside case boundary')
    def dates(s):
        return [date.fromisoformat(d) for d in re.findall(r'\d{4}-\d{2}-\d{2}',s)]
    filed,samples,originals=dates(ev['handover']['observed'])
    circular,=dates(ev['printing']['observed'])
    published,=dates(sources['notice']['scope'])
    require(((samples-filed).days,(originals-filed).days,(circular-filed).days,(published-circular).days)==(2,5,62,3),'toner schedule')
    print('Filing checks passed for 8 sources, 13 observations and 13 tests. Neither filing link is verified.')
if __name__=='__main__': main()

def verify41(root):
 import csv
 def read(k):
  with (root/(k+'.csv')).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
 def need(t,label):
  if not t:raise ValueError(label)
 F,S,X,A,H,W=[read(k+'41')for k in ('archive_files','archive_scope','changes','agreement','framework','case_watch')]
 need([len(y)for y in [F,S,X,A,H,W]]==[22,12,2,4,8,31],'coverage')
 names={x['key']:x for x in F}
 need(len(names)==22 and names['DGA-framework']['sha256']=='8ef480a5e0e684e0032a9b298fc8f3859511b0fe231cc8ee43941a52ae78cfc8','standard')
 need(all(r['observed_digest']==r['prior_digest']and r['outcome']=='identical'for r in W),'rechecks')
 for r in S:
  need('act_combine_gov_cost_'+r['part']+'.csv'in names,'source')
  need(r['rows']==r['distinct_ids']and r['shared_ids']==r['same_day'],'identity')
  need(int(r['events'])==sum(int(r[y])for y in ['same_price','changed_price','price_missing']),'entries')
  need(int(r['shared_changed_price'])<=int(r['shared_with_list'])<=int(r['same_supplier_text'])<=int(r['shared_ids']),'shared')
  need(int(r['with_list'])<=int(r['events'])and int(r['with_list'])<=int(r['rows']),'list')
 for mode,expect in [('CoST',[1402,276,285,93,183,9,113,107,13,7,39]),('procurement',[107259,0,0,0,0,0,113,107,0,0,5320])]:
  need([sum(int(r[y])for r in S if r['branch']==mode)for y in 'rows with_list events changed_price same_price price_missing shared_ids same_supplier_text shared_with_list shared_changed_price prior_matches'.split()]==expect,'branch check')
 need(sum(int(r['rows'])for r in S)-113==108548,'distinct ID union')
 for x in X:
  u,v,g,a,i=[int(x[t+'_satang'])for t in ['old','new','dga','act','detail']]
  need(u>v==a==i and u-v==int(x['difference_satang']),'amount change')
  need(x['reason']=='dash'and x['dates']=='unchanged','no reason stated')
  if x['example']=='A':need(g==v==899783040 and x['summary_satang']=='' and u-v==116960,'A')
  else:need(g==u==7438996600 and int(x['summary_satang'])==v and u-v==202848066,'B')
 m={r['id']:r for r in read('agreement40')}
 for x in A:
  need(all(x[f]==m[x['id']][f]for f in ['detail_satang','dga_satang','print_satang']),'historic fields')
  need(x['change_field']=='empty' and x['inference']=='unknown'and int(x['gap_satang'])==int(x['dga_satang'])-int(x['print_satang']),'unknown change')
 print('PASS 108661 rows, 113 shared, 13 linked change lists, 7 price differences, 2 examples and 31 source checks')
if __name__=='__main__':
 from pathlib import Path
 verify41(Path(__file__).resolve().parent)
"""Check minimized v15.41 filing exhibits offline, under Python -BO or normal mode."""
import csv, hashlib, io, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from datetime import date
P1='62087576777'
P2='66037298094'
SCHEMA={
    'sources': ('source_key source_role public_url sha256 byte_count locator scope', 10, '6c738a4e4b3bc840784ae72d133943839544dcb2c686a0e267664094abfb2b94'),
    'evidence': ('evidence_key source_key project_id locator observed interpretation limit', 15, 'acb4af32bd8108c5313ae5cae7a7e9be9c849f8ab20e54f75aa1216453d670cd'),
    'tests': ('test_key project_id evidence_key test_description outcome missing_record', 15, '61a8abe5cc6439edef378590c4e2f4753006c51a59ffacd9a34e3cdab5fb02e1'),
}
def require(condition,label):
    if not condition: raise ValueError(label)
def table(root,stem):
    fields,n,digest=SCHEMA[stem]
    b=(root/('filing_'+stem+'41.csv')).read_bytes()
    reader=csv.DictReader(io.StringIO(b.decode('utf-8')),strict=True)
    require(reader.fieldnames==fields.split(),stem+' columns')
    index={}
    for r in reader:
        require(None not in r and all(v and v.strip()==v for v in r.values()),stem+' missing cell')
        require(all(not v.startswith(('=','+','-','@')) for v in r.values()),stem+' formula')
        require(all(not re.search(r'\d{12,}|@', v) for k,v in r.items() if k not in ('public_url','sha256')),stem+' unexpected identifier')
        key=r[reader.fieldnames[0]]
        require(key not in index,stem+' duplicate key')
        index[key]=r
    require(len(index)==n,stem+' row count')
    require(hashlib.sha256(b).hexdigest()==digest,stem+' bytes')
    return index
def main(path=None):
    root=Path(path) if path else Path(__file__).resolve().parent
    if not (root/'filing_sources41.csv').is_file() and (root/'data').is_dir():
        root=root/'data'
    sources,ev,tests=[table(root,k) for k in ('sources','evidence','tests')]
    require(set(sources)=={v['source_key'] for v in ev.values()},'source coverage')
    require(set(ev)=={v['evidence_key'] for v in tests.values()},'test coverage')
    cases={
        P1:{'sa':'sa_schedule','sa_start':'sa_opening','sa_end':'sa_offers','c1':'earlier','law1':'receipt archive','framework':'linkage'},
        P2:{'ink':'ink_schedule','toner_start':'ink_opening','toner_end':'ink_offers','c4':'preview pending','law1':'clocks technical','framework':'release'}
    }
    hosts={'sa':'www.excise.go.th','ink':'www.excise.go.th','c1':'www.cpn1.go.th','c4':'infocenter.oic.go.th','law1':'www.etda.or.th','framework':'standard.dga.or.th'}
    for pid,links in cases.items():
        for key,items in links.items():
            r=sources[key]
            url=urlsplit(r['public_url'])
            require(url.scheme=='https' and url.netloc==hosts.get(key,'process5.gprocurement.go.th') and not url.query,'source origin')
            require(re.fullmatch('[0-9a-f]{64}',r['sha256']) and int(r['byte_count'])>0,'source metadata')
            if key not in hosts or key=='c4':
                require('portal only' in r['scope'].lower() and 'archived' in r['scope'],'portal scope')
            for item in items.split():
                e=ev[item]
                t=tests['check_'+item]
                require(e['source_key']==key and t['evidence_key']==item and t['project_id']==e['project_id']==pid,'source or project link')
    def observation(key):
        return ev[key]['observed']
    def counts(key):
        return tuple(map(int,re.findall(r'\b\d+\b',observation(key))))
    for prefix,day,expected in [('sa','2019-09-06',(32,8)),('ink','2023-05-10',(9,2))]:
        record=observation(prefix+'_schedule')
        dates=[date.fromisoformat(d) for d in re.findall(r'\d{4}-\d{2}-\d{2}',record)]
        times=[int(h)*60+int(m) for h,m in re.findall(r'(\d\d):(\d\d)',record)]
        require(dates==[date.fromisoformat(day)] and times==[510,990] and times[1]-times[0]==480 and 'system time' in record,'schedule')
        recipients,bids=counts(prefix+'_opening')
        first,offers,second,awards=counts(prefix+'_offers')
        require((recipients,bids)==expected and (first,second)==(6,7) and bids-offers==awards==1,'stage counts')
        require('unverified' in tests['check_'+prefix+'_offers']['outcome'],'filing status')
    require('section 20' in ev['receipt']['locator'] and 'without establishing' in observation('receipt'),'content comparison')
    require('pending and success' in observation('pending') and 'storage reference' in observation('pending'),'pending state')
    require('Section 5' in sources['law1']['scope'] and 'applicability' in sources['law1']['scope'],'scope of statute')
    require('Private' in ev['linkage']['interpretation'] and 'Open' in ev['release']['interpretation'] and 'postdates' in ev['release']['limit'],'release handling')
    print('Filing checks passed for 10 sources, 15 observations and 15 tests. Neither filing link is verified.')
if __name__=='__main__': main()

def verify42(root):
 import csv
 from collections import Counter
 def read(k):
  with (root/(k+'.csv')).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
 def need(t,label):
  if not t:raise ValueError(label)
 F,L,C,A,T,W=[read(k+'42')for k in ('change_sources','linkage','change_counts','case_prices','case_checks','case_watch')]
 need([len(t)for t in (F,L,C,A,T,W)]==[334,86,21,5,23,31],'scope')
 pins={r['key']:r for r in F};need(len(pins)==334 and all(len(r['sha256'])==64 for r in F),'pins')
 need(all(x['outcome']=='identical' and x['prior_digest']==x['observed_digest']for x in W),'historical rechecks')
 for x in read('archive_files41'):
  if x['key'].endswith('.csv'):need(pins[x['key']]['sha256']==x['sha256'],'archive integrity')
 need(len({(x['part'],x['row'])for x in L})==len({x['code']for x in L})==86,'distinct rows')
 need(Counter(x['outcome']for x in L)=={'included':78,'supplier failed':3,'reference failed':2,'service unavailable':3},'selection')
 for x in L:
  need(all(x['code']+'-'+a in pins for a in ('DGA','act','docs')),'source reference')
  if x['outcome']!='included':
   need(x['services_equal']=='' and x['dga']=='withheld','hold')
   continue
  ok=x['summary_check']=='verified'
  need(ok==(x['summary']!='unknown')==(x['act_print']=='1')==(x['dga_print']!=''),'print basis')
  if ok:need(x['code']+'-summary'in pins and x['act']==x['summary']and x['dga_print']==x['services_equal'],'linked summary')
  if x['services_equal']=='1':need(x['act']==x['dga'],'same service amount')
  if x['act']!='other'and x['dga']!='other':need((x['act']==x['dga'])==(x['services_equal']=='1'),'stages')
 selectors={'all':lambda x:True,'summary':lambda x:x['summary_check']=='verified','unseen':lambda x:x['summary_check']!='verified','primary':lambda x:x['lookup']=='primary','without_previous':lambda x:x['previous_example']=='0','days_changed':lambda x:x['days_changed']=='1','days_unchanged':lambda x:x['days_changed']=='0'}
 need(len({(r['subset'],r['source'])for r in C})==21,'set coverage')
 for r in C:
  S=[x for x in L if x['outcome']=='included'and selectors[r['subset']](x)]
  k=r['source'];counts=Counter(x[k]for x in S)
  need([int(r[j])for j in 'n earlier revised other unobserved different_services dga_old_act_new'.split()]==[len(S),counts['earlier'],counts['revised'],counts['other'],counts['unknown'],sum(x['services_equal']=='0'for x in S),sum(x['dga']=='earlier'and x['act']=='revised'for x in S)],'group reconciliation')
  if r['matched_print']:need(sum(x[k+'_print']=='1'for x in S)==int(r['matched_print']),'printed amount')
 by={r['id']:r for r in read('report_check')}
 for a in A:
  k=a['id'];prior=by[k]
  need(prior['contract_satang']==a['print_satang'] and prior['dga_satang']==a['dga_satang']and prior['award_satang']==a['award_satang'],'original fields')
  need(int(a['gap_satang'])==int(a['dga_satang'])-int(a['print_satang'])and int(a['price_gap_satang'])==int(a['minimum_visible_satang'])-int(a['award_satang']),'differences')
  if a['role']=='historical':need(sum(x['id']==k and x['test'].startswith('additional year') for x in T)==4,'additional years')
 need(57461372-3581407==53879965 and sum('53879965'in x['outcome'] for x in T)==1,'conditional remainder')
 print('PASS 86 price revisions, 78 aligned projects, 21 comparisons, 16 extra year checks, 31 rechecks')
if __name__=='__main__':
 from pathlib import Path
 verify42(Path(__file__).resolve().parent)
"""Check minimized v15.42 filing exhibits offline, under Python -BO or normal mode."""
import csv, hashlib, io, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from datetime import date
P1='62087576777'
P2='66037298094'
SCHEMA={
    'sources': ('source_key source_role public_url sha256 byte_count locator scope', 10, '894b1b2370d1bd7dcac547e7c1e2d11041971f722e87aba270b0076e4a396a9a'),
    'evidence': ('evidence_key source_key project_id locator observed interpretation limit', 18, 'd2becf905361334e66afb8ffa16846b57a258a3c619a6577774c3564aab50dde'),
    'tests': ('test_key project_id evidence_key test_description outcome missing_record', 18, 'c890e4b71dc4757e439a23885f7523db45cd95ce79d9593c0a625bd8d369a3d7'),
}
def require(condition,label):
    if not condition: raise ValueError(label)
def table(root,stem):
    fields,n,digest=SCHEMA[stem]
    b=(root/('filing_'+stem+'42.csv')).read_bytes()
    reader=csv.DictReader(io.StringIO(b.decode('utf-8')),strict=True)
    require(reader.fieldnames==fields.split(),stem+' columns')
    index={}
    for r in reader:
        require(None not in r and all(v and v.strip()==v for v in r.values()),stem+' missing cell')
        require(all(not v.startswith(('=','+','-','@')) for v in r.values()),stem+' formula')
        require(all(not re.search(r'\d{12,}|@', v) for k,v in r.items() if k not in ('public_url','sha256')),stem+' unexpected identifier')
        key=r[reader.fieldnames[0]]
        require(key not in index,stem+' duplicate key')
        index[key]=r
    require(len(index)==n,stem+' row count')
    require(hashlib.sha256(b).hexdigest()==digest,stem+' bytes')
    return index
def main(path=None):
    root=Path(path) if path else Path(__file__).resolve().parent
    if not (root/'filing_sources42.csv').is_file() and (root/'data').is_dir():
        root=root/'data'
    sources,ev,tests=[table(root,k) for k in ('sources','evidence','tests')]
    require(set(sources)=={v['source_key'] for v in ev.values()},'source coverage')
    require(set(ev)=={v['evidence_key'] for v in tests.values()},'test coverage')
    cases={
        P1:{'sa':'sa_schedule sa_limit','sa_start':'sa_opening sa_low','sa_end':'sa_offers sa_budget','advice':'works','adviceb':'alignment','gazette':'sa_round'},
        P2:{'ink':'ink_schedule ink_limit','toner_start':'ink_opening ink_low','toner_end':'ink_offers ink_budget','c4':'edit','gazette':'ink_round delay'}
    }
    hosts={'sa':'www.excise.go.th','ink':'www.excise.go.th','advice':'qsds.go.th','adviceb':'www.phraelocal.go.th','gazette':'thapput.moph.go.th','c4':'infocenter.oic.go.th'}
    for pid,links in cases.items():
        for key,items in links.items():
            r=sources[key]
            url=urlsplit(r['public_url'])
            require(url.scheme=='https' and url.netloc==hosts.get(key,'process5.gprocurement.go.th') and not url.query,'source origin')
            require(re.fullmatch('[0-9a-f]{64}',r['sha256']) and int(r['byte_count'])>0,'source metadata')
            if key not in hosts or key=='c4':
                require('portal only' in r['scope'].lower() and 'archived' in r['scope'],'portal scope')
            for item in items.split():
                e=ev[item]
                t=tests['check_'+item]
                require(e['source_key']==key and t['evidence_key']==item and t['project_id']==e['project_id']==pid,'source or project link')
    def observation(key):
        return ev[key]['observed']
    def counts(key):
        return tuple(map(int,re.findall(r'\b\d+\b',observation(key))))
    for prefix,day,expected in [('sa','2019-09-06',(32,8)),('ink','2023-05-10',(9,2))]:
        record=observation(prefix+'_schedule')
        dates=[date.fromisoformat(d) for d in re.findall(r'\d{4}-\d{2}-\d{2}',record)]
        times=[int(h)*60+int(m) for h,m in re.findall(r'(\d\d):(\d\d)',record)]
        require(dates==[date.fromisoformat(day)] and times==[510,990] and times[1]-times[0]==480 and 'system time' in record,'schedule')
        recipients,bids=counts(prefix+'_opening')
        first,offers,second,awards=counts(prefix+'_offers')
        require((recipients,bids)==expected and (first,second)==(6,7) and bids-offers==awards==1,'stage counts')
        require('unverified' in tests['check_'+prefix+'_offers']['outcome'],'filing status')
        require(counts(prefix+'_budget')==(offers,) and 'below the published budget' in observation(prefix+'_budget'),'price comparison')
        require('matches the opening minimum' in ev[prefix+'_budget']['interpretation'],'minimum comparison')
        require(counts(prefix+'_limit')==((60,) if prefix=='sa' else (90,)),'validity period')
        require('unverified' in ev[prefix+'_round']['limit'],'round status')
    require('typing error' in observation('works') and 'recalculation' in observation('alignment'),'price basis')
    require('after confirmation' in observation('edit') and 'postponement' in observation('delay'),'exception')
    print('Filing checks passed for 10 sources, 18 observations and 18 tests. Neither filing link is verified.')
if __name__=='__main__': main()

def verify44(root):
 import csv
 def read(k):
  with (root/(k+'.csv')).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
 def need(t,label):
  if not t:raise ValueError(label)
 F,R,C,A,B,W=[read(k+'44')for k in ('reference_files','reference_rows','reference_counts','case_refs','bounds','case_watch')]
 need([len(x)for x in (F,R,C,A,B,W)]==[90,83,33,5,5,31],'coverage')
 need(sum(int(x['coverage'])for x in F if x['key'].endswith('part1'))==3127104,'annual rows')
 d={x['file_key']:x for x in read('source_parts')}
 for x in F:
  if x['key'].endswith('part1'):need(d[x['key'][:4]+'.01']['sha256']==x['sha256'],'source hash')
 need(all(x['prior_digest']==x['observed_digest']and x['outcome']=='identical'for x in W),'source rechecks')
 m={x['code']:x for x in read('linkage42')if x['outcome']=='included'}
 need(len(set(x['code']for x in R))==83 and len(m)==78 and set(m)<={x['code']for x in R},'coverage')
 sets=dict(present=R,paired=[x for x in R if x['code']in m],historic=[x for x in A if x['location']!='Phimai'])
 for t in C:
  f=t['comparison'];l=sets[t['sample']]
  if f.startswith('external_'):
   c={'present':(80,79),'paired':(76,75),'historic':(4,4)}[t['sample']][int(f=='external_office')]
   need([int(t[x])for x in ('tested','none','one','many','correct_single','survives','max_rows','after_removal_none','after_removal_one','after_removal_many')]==[len(l),len(l)-c,c,0,c,c,1,len(l),0,0],'DGA name check')
   continue
  a=[int(v[f])for v in l]
  b=[n-(int(x['literal_retained']) if f=='literal'else 1)for n,x in zip(a,l)]
  need(min(b)>=0 and [int(t[x])for x in ('tested','none','one','many','correct_single','survives','max_rows','after_removal_none','after_removal_one','after_removal_many')]==[len(a),a.count(0),a.count(1),sum(n>1 for n in a),sum(n==1 and v==0 for n,v in zip(a,b)),sum(n!=v for n,v in zip(a,b)),max(a),b.count(0),b.count(1),sum(n>1 for n in b)],'candidate sets')
 for v in R+A:need(int(v['normalized'])>=int(v['same_day'])>=int(v['agency_day'])==int(v['office_day'])==1,'narrowing')
 for x in A:
  need(int(x['dga_satang'])-int(x['print_satang'])==int(x['gap_satang']),'amount')
  r=next(v for v in read('case_prices42')if v['id']==x['id'])
  need(r['price_gap_satang']==x['opening_gap_satang']and r['print_satang']==x['print_satang'],'opening')
 for x in B:
  name=x['sample'];s=[m[v['code']]for v in sets['paired']if {'all':True,'literal':v['literal_retained']=='1','different':v['literal_retained']=='0','without_previous':m[v['code']]['previous_example']=='0','primary':m[v['code']]['lookup']=='primary'}[name]]
  obs=[v for v in s if v['summary_check']=='verified'];delta=sum(int(v['act_print'])-int(v['dga_print']) for v in obs)
  w=sum(v['summary_check']!='verified' and v['services_equal']=='0'for v in s)
  need([int(x[f])for f in ['compared','observed','known_difference','missing','unresolved_differences','low','high']]==[len(s),len(obs),delta,len(s)-len(obs),w,delta-w,delta+w],'bounds')
 need(B[0]['low']=='21'and B[0]['high']=='27','full set')
 print('PASS 3127104 rows in six file inventories, 83 controls, 33 comparison rows, 5 bounds and 31 rechecks')
if __name__=='__main__':
 from pathlib import Path
 verify44(Path(__file__).resolve().parent)
"""Verify the public individual-notice exhibits offline, including under Python -BO."""
import csv
import hashlib
import io
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path else Path(__file__).resolve().parent
    if not (root / 'filing_sources44.csv').exists() and (root / 'data').is_dir():
        root = root / 'data'

    def check(ok, message):
        if not ok:
            raise ValueError(message)

    def table(stem, columns, count, digest):
        raw = (root / ('filing_' + stem + '44.csv')).read_bytes()
        rows = csv.DictReader(io.StringIO(raw.decode('utf-8')), strict=True)
        check(rows.fieldnames == columns.split(), stem + ' headers')
        index = {}
        for row in rows:
            check(None not in row and all(v and v == v.strip() for v in row.values()), stem + ' missing cell')
            check(all(not v.startswith(('=', '+', '-', chr(64))) for v in row.values()), stem + ' formula')
            check(all(not re.search(r'\d{12,}', v) for k, v in row.items()
                      if k not in ('public_url', 'sha256')), stem + ' identifier')
            key = row[rows.fieldnames[0]]
            check(key not in index, stem + ' duplicate')
            index[key] = row
        check(len(index) == count, stem + ' count')
        check(hashlib.sha256(raw).hexdigest() == digest, stem + ' file changed')
        return index

    sources = table('sources', 'source_key source_role public_url sha256 byte_count locator scope',
                    10, 'afa219cb43820a1a41b21b4651ca600eb31d3d8cccef3a553262c4f305f7d12f')
    evidence = table('evidence', 'evidence_key source_key project_id locator observed interpretation limit',
                     17, 'c50e490034cedac0d2814796720e6885cd4f4d4a96c7c165a4f3a64824593371')
    tests = table('tests', 'test_key project_id evidence_key test_description outcome missing_record',
                  17, 'b7b8cdad6c6515195fbca702d592c74de853b002195263580aef3033a7877479')
    check(set(sources) == {r['source_key'] for r in evidence.values()}, 'source coverage')
    check(set(evidence) == {r['evidence_key'] for r in tests.values()}, 'test coverage')
    portals = {'sa_start': 'process5.gprocurement.go.th', 'toner_start': 'process5.gprocurement.go.th',
               'guide': 'infocenter.oic.go.th'}
    hosts = dict(portals, forms='dps.wu.ac.th', notices='www.moc.go.th')
    links = {
        '62087576777': {'sa': 'lists total', 'sa_start': 'count', 'award': 'day', 'saindex': 'post',
                        'guide': 'reason print number'},
        '66037298094': {'ink': 'lists total', 'toner_start': 'count', 'index': 'dates', 'forms': 'terms',
                        'notices': 'rule sets rank outcome'},
    }
    for pid, mapping in links.items():
        for source, names in mapping.items():
            r = sources[source]
            u = urlsplit(r['public_url'])
            check(u.scheme == 'https' and u.netloc == hosts.get(source, 'www.excise.go.th'), 'source host')
            check(re.fullmatch('[0-9a-f]{64}', r['sha256']) and int(r['byte_count']) > 0, 'source data')
            if source in portals:
                check('portal only' in r['scope'].lower() and 'archived' in r['scope'], 'portal scope')
            for name in names.split():
                key = ('sa_' if pid.startswith('62') else 'ink_') + name
                e, t = evidence[key], tests['check_' + key]
                check(e['source_key'] == source and t['evidence_key'] == key, 'source link')
                check(e['project_id'] == t['project_id'] == pid, 'case link')

    def dates(key):
        return [date.fromisoformat(d) for d in re.findall(r'\d{4}-\d{2}-\d{2}', evidence[key]['observed'])]

    for prefix, counts in [('sa', [32, 8]), ('ink', [9, 2])]:
        e = evidence[prefix + '_count']
        check(list(map(int, re.findall(r'\d+', e['observed']))) == counts, 'opening counts')
        check(str(counts[1]) + ' individual results' in e['interpretation'], 'notice target')
        check('cannot establish' in evidence[prefix + '_lists']['limit'], 'display boundary')
    check((dates('sa_post')[0] - dates('sa_day')[0]).days == 1, 'listing lag')
    check('copies the award announcement date' in evidence['sa_number']['observed'], 'date provenance')
    draft, invitation, award = dates('ink_dates')
    check(dates('ink_terms') == dates('ink_rule') == [date(2023, 4, 3)], 'transition')
    check(draft < dates('ink_rule')[0] < invitation < award, 'event order')
    check('rank' in evidence['ink_rank']['observed'] and 'no quoted amount' in evidence['ink_rank']['limit'],
          'rank boundary')
    check('No completed notices' in evidence['ink_sets']['limit'], 'notice status')
    print('Filing checks passed for 10 sources, 17 observations and 17 tests. Neither receipt link is verified.')


if __name__=='__main__': main()

def verify45(root):
 import csv
 from collections import Counter
 def read(k):
  with (root/(k+'.csv')).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
 def need(t,label):
  if not t:raise ValueError(label)
 I,R,S,A,Y,W=[read(k+'45')for k in ('inventory','candidates','comparison','cases','years','case_watch')]
 need([len(x)for x in (I,R,S,A,Y,W)]==[39,62,66,5,4,31],'coverage')
 need(len({x['key'] for x in I})==len({x['url']for x in I})==len({x['sha256']for x in I})==39,'part inventory')
 need(all(x['prior_digest']==x['observed_digest']and x['outcome']=='identical' for x in W),'rechecks')
 prior={x['key']:x for x in read('reference_files44')}
 for y in Y:
  q=[x for x in I if x['fy']==y['fy']]
  need(sorted(int(x['part']) for x in q)==list(range(1,int(y['parts'])+1)),'part order')
  need(all(sum(int(x[k]) for x in q)==int(y[k]) for k in ('parsed','set_aside','agency_rows','size')),'year totals')
  need(next(x['sha256']for x in q if x['part']=='1')==prior[y['fy']+'-part1']['sha256'],'retained evidence')
 old={x['code']:x for x in read('reference_rows44')};cases={x['id']:x for x in read('case_refs44')}
 names='literal normalized same_day agency_day office_day day_any agency_day_any office_day_any office ext_dept ext_office'.split()
 need(Counter(x['sample']for x in R)=={'control':57,'case':4,'comparison':1} and len({x['code']for x in R})==62,'controls')
 for r in R:
  k=r['code'];o=old.get(k,cases.get(k))
  need(o and o['fy']==r['fy']and int(r['project_rows'])>=1,'reference')
  if r['sample']=='control':need(prior[k]['sha256']==r['dga_digest'],'service digest')
  for f in names:
   if f in names[:9]:need(o[f]==r['first_'+f],'baseline')
   need(0<=int(r['first_'+f])<=int(r['all_'+f]),'nested files')
  for g in ('first_','all_'):
   need(int(r[g+'normalized'])>=int(r[g+'same_day'])>=int(r[g+'agency_day'])>=int(r[g+'office_day'])>=1,'progression')
 need(len({(x['scope'],x['rule'],x['sample'])for x in S})==len(S),'summary keys')
 for t in S:
  s=[x for x in R if x['sample']==t['sample']]
  field=t['rule'];z=[int(x[t['scope']+'_'+field]) for x in s]
  flags=[int(x['literal_retained']) if field=='literal' else int(x['first_'+field]) if field in ('ext_office','ext_dept')else 1 for x in s]
  after=[a-b for a,b in zip(z,flags)]
  need(min(after)>=0 and max(flags)<=1,'deletion')
  need([int(t[f])for f in 'tested zero one many correct_single unique_wrong after_zero after_one after_many max_rows'.split()]==[len(s),z.count(0),z.count(1),sum(v>1 for v in z),sum(i==1 and f==1 for i,f in zip(z,flags)),sum(i==1 and f==0 for i,f in zip(z,flags)),after.count(0),after.count(1),sum(v>1 for v in after),max(z)],'summary')
 for x in A:
  r,=[t for t in R if t['code']==x['id']]
  for k,f in [('project_rows','project_rows'),('first_reference','first_normalized'),('all_reference','all_normalized'),('first_day','first_same_day'),('all_day','all_same_day'),('agency_day','all_agency_day'),('office_day','all_office_day'),('dga_office','all_ext_office')]:need(x[k]==r[f],'detail')
  need(all(x[t]==cases[x['id']][t]for t in ('gap_satang','opening_gap_satang')),'unresolved differences')
 print('PASS 39 catalog files, 62 reference queries, 66 comparison cells, 31 source rechecks')
if __name__=='__main__':
 from pathlib import Path
 verify45(Path(__file__).resolve().parent)
"""Verify the public document timing exhibits offline, including under Python -BO."""
import csv
import hashlib
import io
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path else Path(__file__).resolve().parent
    if not (root / 'filing_sources45.csv').exists() and (root / 'data').is_dir():
        root = root / 'data'

    def check(ok, message):
        if not ok:
            raise ValueError(message)

    def table(stem, columns, count, digest):
        raw = (root / ('filing_' + stem + '45.csv')).read_bytes()
        rows = csv.DictReader(io.StringIO(raw.decode('utf-8')), strict=True)
        check(rows.fieldnames == columns.split(), stem + ' headers')
        index = {}
        for row in rows:
            check(None not in row and all(v and v == v.strip() for v in row.values()), stem + ' missing cell')
            check(all(not v.startswith(('=', '+', '-', chr(64))) for v in row.values()), stem + ' formula')
            check(all(not re.search(r'\d{12,}', v) for k, v in row.items()
                      if k not in ('public_url', 'sha256')), stem + ' identifier')
            key = row[rows.fieldnames[0]]
            check(key not in index, stem + ' duplicate')
            index[key] = row
        check(len(index) == count, stem + ' count')
        check(hashlib.sha256(raw).hexdigest() == digest, stem + ' file changed')
        return index

    sources = table('sources', 'source_key source_role public_url sha256 byte_count locator scope',
                    11, '4df0a7a09a6c82734648365eda795b1d2e6a931c5e636f666438c46ef2eb9cbc')
    evidence = table('evidence', 'evidence_key source_key project_id locator observed interpretation limit',
                     15, '215d58b744376858474533f4e7ab46421fc4ed1a3703f69207ca9fbcfccdc61b')
    tests = table('tests', 'test_key project_id evidence_key test_description outcome missing_record',
                  15, '4282c82a0029406ecbd852ba582e0e25bc8e26d2bedd8670a6cb98ef747957c7')
    check(set(sources) == {r['source_key'] for r in evidence.values()}, 'source coverage')
    check(set(evidence) == {r['evidence_key'] for r in tests.values()}, 'test coverage')
    for sid, s in sources.items():
        u = urlsplit(s['public_url'])
        check(u.scheme == 'https' and u.netloc.endswith(('.go.th', '.or.th')), 'source host')
        check(re.fullmatch('[0-9a-f]{64}', s['sha256']) and int(s['byte_count']) > 0, 'source data')
        if sid.endswith(('_start', '_end')) or sid == 'admin':
            check('portal only' in s['scope'].lower() and 'archived' in s['scope'], 'portal scope')

    def day(key):
        return date.fromisoformat(re.search(r'\d{4}-\d{2}-\d{2}', evidence[key]['observed'])[0])

    def stamp(key):
        value = re.search(r'\d{4}-\d{2}-\d{2}T\d\d:\d\d:\d\d[+]07:00', evidence[key]['observed'])
        check(value, 'PDF timestamp')
        return datetime.fromisoformat(value[0])

    reports = []
    for k, pid, op, n, days in [('sa', '62087576777', 'sa', 8, 1), ('ink', '66037298094', 'toner', 2, 0)]:
        links = dict(close=op+'_start', pdf=op+'_start', award=k+'_notice',
                     contract=op+'_end', dga=k+'_record')
        links.update(dict(weight='act', service='change') if k == 'sa'
                     else dict(entry='act', clock='admin', split='admin'))
        for tail, src in links.items():
            key = k + '_' + tail
            e, t = evidence[key], tests['check_' + key]
            check(e['source_key'] == src and t['evidence_key'] == key, 'source link')
            check(e['project_id'] == t['project_id'] == pid, 'case link')
        closing = day(k+'_close')
        check(str(n)+' bidders' in evidence[k+'_close']['observed'], 'bidders')
        check('at 16:30' in evidence[k+'_close']['observed'], 'closing time')
        opened = stamp(k+'_pdf')
        award = day(k+'_award')
        signed = day(k+'_contract')
        report = stamp(k+'_contract')
        check((stamp(k+'_award').date()-award).days == days, 'award date comparison')
        check(closing < award < signed == day(k+'_dga') < report.date(), 'date sequence')
        if k == 'sa':
            check((opened - datetime.fromisoformat(str(closing)+'T16:30:00+07:00')).total_seconds() == 91,
                  'opening comparison')
        else:
            check((opened.date()-closing).days == 175 and opened.date() > signed, 'opening comparison')
        reports.append(report)
    check((reports[1]-reports[0]).total_seconds() == 32, 'contract file separation')
    check(day('sa_contract') < date(2021, 5, 1) < day('ink_close'), 'reporting schedule')
    check('Neither support timestamp' in evidence['ink_clock']['limit'], 'support boundary')
    print('Filing checks passed for 11 sources, 15 observations and 15 tests. Neither receipt link is verified.')


if __name__=='__main__': main()

def verify46(root):
    from fractions import Fraction as F
    import csv,itertools
    def read(name):
        with (root/(name+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
    def require(ok,reason):
        if not ok:raise ValueError('46 / '+reason)
    I,B,D,C,T,W=[read(n+'46') for n in ['amount_parts','bins','omission','checks','residual','case_watch']]
    def index(rows,*keys):
        d={tuple(r[k]for k in keys):r for r in rows}
        require(len(d)==len(rows),'unique results')
        return d
    def totals(row,cols):return sum(int(row[c])for c in cols.split())
    def col(group,k):return sum(int(r[k])for r in group)
    require([len(z)for z in [I,B,D,C,T,W]]==[39,24,12,5,8,31],'counts')
    src=index(read('inventory45'),'key')
    earlier=index(read('case_watch45'),'key')
    require(index(W,'key').keys()==earlier.keys(),'source keys')
    for row in W:
        old=earlier[row['key'],]
        require(row['prior_digest']==old['observed_digest']==row['observed_digest']and row['url']==old['url']and row['outcome']=='identical','source changes')
    require(index(I,'key').keys()==src.keys(),'file keys')
    for r in I:
        old=src[r['key'],]
        require(all(old[x]==r[x]for x in ['fy','part','parsed','sha256'])and old['agency_rows']==r['agency'],'file lineage')
        require(totals(r,'equal unequal unavailable')==int(r['parsed']),'file counts')
    b=index(B,'fy','scope','multiplicity');d=index(D,'fy','scope');u=index(T,'fy','multiplicity')
    for y in ['2561','2562','2564','2566']:
        for s in ['all','agency','positive_named']:
            for k in ['single','repeated']:
                row=b[y,s,k]
                require(totals(row,'incomplete mixed_price balanced unbalanced')==int(row['keys_n']),'group partition')
                require(int(row['all_rows_differ'])<=int(row['balanced'])and int(row['positive_balance'])<=int(row['balanced']),'positive subset')
                if s=='all':
                    r=u[y,k]
                    require(r['equal']==row['balanced']and totals(r,'below above')==int(row['unbalanced']),'direction')
                    require(int(r['equal'])<=int(r['within_satang'])<=int(r['within_baht'])<=int(r['within_hundred'])<=int(r['tested'])==totals(row,'balanced unbalanced'),'tolerances')
            row=b[y,s,'repeated'];z=d[y,s]
            require(z['balanced']==row['balanced']and int(z['tested'])==totals(row,'balanced unbalanced'),'eligible sums')
            require(int(z['still_equal_after_drop'])==totals(z,'equal_before_drop new_exact_after_drop')-int(z['broken_after_drop']),'removal')
            require(int(z['rows'])+int(row['missing_rows'])<=int(row['rows_n'])and int(z['new_exact_after_drop'])==0,'removal counts')
        group=[r for r in I if r['fy']==y];full=[b[y,'all',k]for k in ['single','repeated']]
        for i,f in [('parsed','rows_n'),('unequal','unequal_rows'),('unavailable','missing_rows')]:
            require(col(group,i)==col(full,f),'annual rows')
        require(col(group,'agency')==col([r for r in B if r['fy']==y and r['scope']=='agency'],'rows_n'),'agency')
    prices=index(read('case_refs44'),'id')
    require(index(C,'id').keys()==prices.keys(),'examples')
    for r in C:
        old=prices[r['id'],]
        require(r['rows']=='1' and r['total_satang']==r['agreed_satang']==old['dga_satang']and old['print_satang']==r['summary_satang'],'case values')
        require(r['gap_satang']==old['gap_satang']and r['opening_gap_satang']==old['opening_gap_satang'],'remaining questions')
        t=int(r['gap_satang'])
        if t==0:continue
        # For a fixed first reduction, the other quantity must fall in one rounding interval.
        L=[]
        for x in read('estimate_lines'):
            if x['id']!=r['id']or x['grid']=='fixed':continue
            scale=1 if x['grid']=='integer'else 100
            step=F(x['factor'])*int(x['rate_satang'])*10000/scale
            require(step.denominator==1 and step>10000,'increments')
            L.append((int(scale*F(x['quantity'])),int(step)))
        scenarios=0;hits=[0,0];pairs=[0,0]
        for left,right in itertools.combinations(L,2):
            (n,a),(m,c)=sorted((left,right))
            scenarios+=n*m
            for j in [0,1]:
                count=0
                for h in range(1,min(n,(10000*t+4999)//a)+1):
                    used=h*a if j==0 else 10000*((h*a+5000)//10000)
                    low=10000*t-used-5000
                    first=max(1,-((-low)//c))
                    last=min(m,(low+9999)//c)
                    count+=max(0,last-first+1)
                pairs[j]+=count>0
                hits[j]+=count
        require(scenarios==int(r['pairs_tested']),'pair counts')
        for j,f in enumerate(('sum_nearest','line_nearest')):
            require(hits[j]==int(r[f+'_hits']) and pairs[j]==int(r[f+'_pair_types']),'rounding matches')
    print('PASS 39 files, 24 group counts, 12 withdrawal checks, eight tolerances, two rounding searches and 31 responses')
if __name__=='__main__':
    from pathlib import Path
    verify46(Path(__file__).resolve().parent)

"""Check the filing sequence and transition evidence offline, including under Python -BO."""
import csv
import hashlib
import io
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path else Path(__file__).resolve().parent
    if not (root / 'filing_sources46.csv').exists() and (root / 'data').is_dir():
        root = root / 'data'

    def check(ok, reason):
        if not ok:
            raise ValueError(reason)

    digests = {}

    def table(stem, fields, count, expected):
        raw = (root / ('filing_' + stem + '46.csv')).read_bytes()
        reader = csv.DictReader(io.StringIO(raw.decode('utf-8')), strict=True)
        check(reader.fieldnames == fields.split(), stem + ' headers')
        rows = {}
        for row in reader:
            check(None not in row and all(v and v == v.strip() for v in row.values()), stem + ' cell')
            check(all(not v.startswith(('=', '+', '-', chr(64))) for v in row.values()), stem + ' formula')
            check(all(not re.search(r'\d{12,}', v) for k, v in row.items() if k != 'sha256'), stem + ' number')
            key = row[reader.fieldnames[0]]
            check(key not in rows, stem + ' duplicate')
            rows[key] = row
        check(len(rows) == count, stem + ' count')
        digests[stem] = (hashlib.sha256(raw).hexdigest(), expected)
        return rows

    sources = table('sources', 'source_key source_role public_url sha256 byte_count locator scope',
                    12, 'f89032c1a83110e20f0ecccf254e330f6e4006390cef892d9178b0d65d26e3b7')
    evidence = table('evidence', 'evidence_key source_key project_id locator observed interpretation limit',
                     17, '11a2208f45c0e04ace4362c8951f99af508d9f458dd2ec189d8052c9f1e8288c')
    tests = table('tests', 'test_key project_id evidence_key test_description outcome missing_record',
                  17, '874718705c29606e7de29b53c1a8c200fe7f5bdf08c595ec1783d2ce144bcd0a')
    check(set(sources) == {e['source_key'] for e in evidence.values()}, 'source coverage')
    check(set(evidence) == {t['evidence_key'] for t in tests.values()}, 'test coverage')
    check(len({s['sha256'] for s in sources.values()}) == len(sources), 'duplicate source bytes')
    for key, row in sources.items():
        u = urlsplit(row['public_url'])
        check(u.scheme == 'https' and u.netloc.endswith(('.go.th', '.or.th', '.ac.th')), 'source host')
        check(not (u.query or u.fragment or u.username or u.password), 'source URL')
        check(re.fullmatch('[a-f0-9]{64}', row['sha256']) and int(row['byte_count']) > 0, 'source metadata')
        if key.endswith('_open'):
            check('Portal only' in row['scope'] and 'archived' in row['scope'], 'portal scope')

    for pid, prefix, links in [
        ('62087576777', 'sa_', dict(window='sa_terms', case='sa_open', timeline='earlier',
                                   repeat='repeat', change='repeat', clock='sa_open')),
        ('66037298094', 'ink_', dict(index='index', draft='draft_invite', draft_terms='draft_terms',
                                    invite='ink_notice', prepare='ink_notice', terms='ink_terms',
                                    case='ink_open', hours='change', list='change', cutover='change',
                                    route='training'))]:
        for tail, source in links.items():
            key = prefix + tail
            check(key in evidence and 'check_' + key in tests, 'record key')
            e, t = evidence[key], tests['check_' + key]
            check(e['project_id'] == t['project_id'] == pid, key + ' project')
            check(e['source_key'] == source and t['evidence_key'] == key, key + ' linkage')

    def obs(key):
        return evidence[key]['observed']

    def days(key):
        return [date.fromisoformat(s) for s in re.findall(r'\d{4}-\d{2}-\d{2}', obs(key))]

    def clocks(key):
        return [int(h) * 60 + int(m) for h, m in re.findall(r'(?<!:)\b(\d\d):(\d\d)\b', obs(key))]

    def stamp(key):
        m = re.search(r'\d{4}-\d{2}-\d{2}T\d\d:\d\d:\d\d[+]07:00', obs(key))
        check(m, 'PDF timestamp')
        return datetime.fromisoformat(m[0])

    for key, recipients, bidders in [('sa_case', 32, 8), ('ink_case', 9, 2)]:
        check(f'{recipients} document recipients, {bidders} bidders' in obs(key), key + ' counts')
        check(clocks(key) == [990], key + ' close')
    check(clocks('sa_window') == clocks('ink_terms') == clocks('ink_invite') ==
          clocks('ink_route') == [510, 990], 'published windows')
    check(days('sa_case') == days('sa_window') == [stamp('sa_clock').date()], 'Sa Kaeo date')
    check(all('16:30:01' in obs(key) for key in ('sa_timeline', 'sa_repeat')), 'training time')
    example = stamp('sa_clock').replace(hour=16, minute=30, second=1)
    check((stamp('sa_clock') - example).total_seconds() == 90, 'time comparison')
    check('90 seconds' in evidence['sa_clock']['interpretation'] and
          'no actual publication delay' in evidence['sa_clock']['limit'], 'clock boundary')
    draft, invitation = days('ink_index')
    transition, = days('ink_cutover')
    check((transition - draft).days == 4 and (invitation - transition).days == 16, 'transition dates')
    check(stamp('ink_draft').date() == draft == stamp('ink_draft_terms').date(), 'draft dates')
    check((stamp('ink_draft_terms') - stamp('ink_draft')).total_seconds() == 128, 'draft file times')
    check(all('blank' in obs(k) for k in ('ink_draft', 'ink_draft_terms')), 'draft fields')
    check(days('ink_case') == days('ink_terms') and days('ink_invite') == [invitation] + days('ink_case'),
          'toner dates')
    a, b, c, d = clocks('ink_hours')
    check(b - a == d - c == 180 and clocks('ink_case')[0] - d == 30, 'Phase 5 windows')
    for stem, (actual, expected) in digests.items():
        check(actual == expected, stem + ' file changed')
    print('Filing checks passed for 12 sources, 17 observations and 17 tests. Both receipt links remain unverified.')


if __name__=='__main__': main()

def verify47(root):
    """Rebuild stage screens and matched line pairs using the public numeric inputs."""
    from fractions import Fraction as F
    from itertools import combinations
    from decimal import Decimal,ROUND_HALF_UP
    from collections import Counter
    import csv
    def rows(n):
        with (root/(n+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
    def need(ok,k):
        if not ok:raise ValueError('47 / '+k)
    def idx(t,f='id'):
        d={r[f]:r for r in t};need(len(d)==len(t),'duplicates');return d
    def ratio(a,r,b):
        return str((100*Decimal(abs(r-a))/Decimal(b)).quantize(Decimal('.0001'),rounding=ROUND_HALF_UP))
    refs=idx(rows('registers'));agr=idx(rows('agreements'));c0=idx(rows('case_prices42'))
    L,H,B,Q,Fx,W=[rows(n+'47')for n in ['lookup','pathways','switch','cases','levels','case_watch']]
    need([len(t)for t in (L,H,B,Q,Fx,W)]==[274,274,12,5,28,31],'scope')
    l=idx(L);h=idx(H);q=idx(Q);need(l.keys()==h.keys()==refs.keys()and q.keys()==c0.keys(),'linkage')
    old=idx(rows('case_watch46'),'key');need(idx(W,'key').keys()==old.keys(),'refresh keys')
    for t in W:
        p=old[t['key']]
        need(t['url']==p['url']and t['prior_digest']==t['observed_digest']==p['observed_digest']and t['outcome']=='identical','source recheck')
    archived_lines=rows('service_contracts')
    selected={}
    for k,r in l.items():
        row=h[k];a=refs[k]
        need(r['fy']==row['fy']==a['fy']and row['method']==a['method'],'labels')
        need(r['url']=='https://api-govspending.data.go.th/api/get/egp/project_detail?project_id='+k+'&year='+r['fy']and len(r['digest'])==64,'source URL')
        need(a['award_satang']==row['award_satang']and row['registered_satang']==a['dga_satang'],'register totals')
        o,z,b,d=map(int,(a['award_satang'],r['reference_satang'],r['budget_satang'],r['service_satang']))
        group=[x for x in archived_lines if x['id']==k and x['fy']==r['fy']]
        need(len(group)==int(r['lines']) and sum(int(v['value_satang'])for v in group)==int(r['line_sum_satang'])and o-d==int(row['difference_satang']),'gross lines')
        need(d==sum(int(v['value_satang'])for v in group if v['role']!='component'),'role-aware service')
        if any(v['role']=='component'for v in group):
            need(sum(int(v['value_satang'])for v in group if v['role']=='component')==sum(int(v['value_satang'])for v in group if v['role']=='joint')==d,'joint and part')
        reason='not works' if r['kind']!='works' else 'more than one contract row'if int(r['lines'])!=1 else 'member basis' if 'member'in [a['basis'],agr.get(k,{}).get('scope')] else 'incomplete' if min(o,z,b,d)<=0 or str(d)!=a['dga_satang']else 'included'
        need(row['scope']==reason,'eligibility')
        if reason=='included':
            scores=[F(abs(z-o),o),F(abs(z-o),z),F(abs(z-d),d),F(abs(b-o),b)]
            selected[k]=scores
            need([int(row[t])for t in ('proxy','reference','later','budget')]==[int(u>=F(3,20))for u in scores],'threshold')
            need(row['proxy_pct']==ratio(z,o,o)and row['reference_pct']==ratio(z,o,z),'display')
        else:need(all(row[t]=='outside'for t in ['proxy','reference','later','budget']),'masked')
        if k not in q:continue
        y=q[k];p=c0[k];v=int(p['print_satang'])
        need([int(y[t])for t in ('award_satang','service_satang','print_satang','reference_satang','first_satang','second_satang','combined_satang','opening_satang')]==[o,d,v,z,o-d,d-v,o-v,int(p['price_gap_satang'])],'example')
        if reason=='included'and o<=z:need(int(y['limit_satang'])==100*z//115,'boundary')
        if d==v:continue
        # Independent inverse rounding interval. Both steps use the same pair of lines.
        grid=[]
        for entry in rows('estimate_lines'):
            if entry['id']!=k or entry['grid']=='fixed':continue
            scale=1 if entry['grid']=='integer'else 100
            step=F(entry['factor'])*int(entry['rate_satang'])*10000/scale
            need(step.denominator==1 and step>10000,'grid')
            grid.append((int(scale*F(entry['quantity'])),int(step)))
        counts=[0]*5
        for left,right in combinations(grid,2):
            (n,x),(m,y0)=sorted((left,right))
            def solve(target):
                result=[]
                for i in range(1,min(n,(target*10000+4999)//x)+1):
                    remain=target-(i*x+5000)//10000
                    j=(remain*10000+4999)//y0
                    if 1<=j<=m and (j*y0+5000)//10000==remain:result.append((i,j))
                return result
            first,second=solve(o-d),solve(d-v)
            accepted=sum(i+j<=n and a0+b0<=m for i,a0 in first for j,b0 in second)
            for j,t in enumerate([len(first),len(second),len(first)*len(second),accepted,int(accepted>0)]):counts[j]+=t
        need(counts==[int(y[t])for t in ('first_pairs','second_pairs','same_lines','within_cap','unique_line_pairs')],'paired quantities')
    need(len({(r['population'],r['comparison'])for r in B})==12 and len({(r['population'],r['rate'])for r in Fx})==28,'cells')
    for name in ('all works','electronic bidding','selection','excluding five examples'):
        ids=[k for k in selected if name=='all works'or name=='electronic bidding'and h[k]['method']=='EB'or name=='selection'and h[k]['method']=='SEL'or name=='excluding five examples'and k not in q]
        for i,k in enumerate(['reference','later','budget'],1):
            r,=[a for a in B if a['population']==name and a['comparison']==k]
            freq=Counter((selected[p][0]>=F(3,20),selected[p][i]>=F(3,20))for p in ids)
            need(int(r['tested'])==len(ids)and [int(r[t])for t in ('neither','only_proxy','only_alternate','both')]==[freq[s]for s in [(0,0),(1,0),(0,1),(1,1)]],'switches')
        for level in [5,10,14,15,16,20,25]:
            r,=[a for a in Fx if a['population']==name and int(a['rate'])==level]
            need(int(r['tested'])==len(ids)and all(int(r[t])==sum(selected[p][i]>=F(level,100)for p in ids)for i,t in enumerate(('proxy','reference','later','budget'))),'sensitivity')
    print('PASS 274 source checks, 12 comparisons, 28 threshold rows, five examples and both joint quantity searches')
if __name__=='__main__':
    from pathlib import Path
    verify47(Path(__file__).resolve().parent)

"""Check the price records and form versions offline, including under Python -BO."""
import csv
import hashlib
import io
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path else Path(__file__).resolve().parent
    if not (root / 'filing_sources47.csv').exists() and (root / 'data').is_dir():
        root = root / 'data'

    def check(ok, reason):
        if not ok:
            raise ValueError(reason)

    digests = {}

    def table(stem, fields, count, expected):
        raw = (root / ('filing_' + stem + '47.csv')).read_bytes()
        reader = csv.DictReader(io.StringIO(raw.decode('utf-8')), strict=True)
        check(reader.fieldnames == fields.split(), stem + ' headers')
        rows = {}
        for row in reader:
            check(None not in row and all(v and v == v.strip() for v in row.values()), stem + ' cell')
            check(all(not v.startswith(('=', '+', '-', chr(64))) for v in row.values()), stem + ' formula')
            check(all(not re.search(r'\d{12,}', v) for k, v in row.items() if k != 'sha256'), stem + ' number')
            key = row[reader.fieldnames[0]]
            check(key not in rows, stem + ' duplicate')
            rows[key] = row
        check(len(rows) == count, stem + ' count')
        digests[stem] = (hashlib.sha256(raw).hexdigest(), expected)
        return rows

    sources = table('sources', 'source_key source_role public_url sha256 byte_count locator scope',
                    13, '9114cc71afb18b6c002b45dd6f7f83ba062a389d2328077e61d6d90a10dd58ef')
    evidence = table('evidence', 'evidence_key source_key project_id locator observed interpretation limit',
                    18, 'f039c0e2ad5e723b3b1f874880ed359d4c0cb397321ec2e4744a12d64d28070b')
    tests = table('tests', 'test_key project_id evidence_key test_description outcome missing_record',
                    18, '33e7efa1dff0146b6493f3ea24cd9090280bfb89018f3ddce0ca4bfb0e9a1337')
    check(set(sources) == {e['source_key'] for e in evidence.values()}, 'source coverage')
    check(set(evidence) == {t['evidence_key'] for t in tests.values()}, 'test coverage')
    check(len({s['sha256'] for s in sources.values()}) == len(sources), 'duplicate source bytes')
    for key, row in sources.items():
        u = urlsplit(row['public_url'])
        check(u.scheme == 'https' and u.netloc.endswith(('.go.th', '.or.th', '.ac.th')), 'source host')
        check(not (u.query or u.fragment or u.username or u.password), 'source URL')
        check(re.fullmatch('[a-f0-9]{64}', row['sha256']) and int(row['byte_count']) > 0, 'source metadata')
        if key.endswith(('_open', '_end')) or key == 'c56':
            check('Portal only' in row['scope'] and 'archived' in row['scope'], 'portal scope')

    for pid, prefix, links in [
        ('62087576777', 'sa_', dict(open='sa_open', notice='sa_notice', end='sa_end',
                                   parts='sa_terms', priority='c149', higher='c149', lower='c149',
                                   form='c452', cutoff='c452')),
        ('66037298094', 'ink_', dict(open='ink_open', end='ink_end', index='ink_index', draft='ink_draft',
                                    terms='ink_terms', change='c56', total='c56', screen='c56', add='training'))]:
        for tail, source in links.items():
            key = prefix + tail
            check(key in evidence and 'check_' + key in tests, 'record key')
            e, t = evidence[key], tests['check_' + key]
            check(e['project_id'] == t['project_id'] == pid, key + ' project')
            check(e['source_key'] == source and t['evidence_key'] == key, key + ' linkage')

    def value(key, field='observed'):
        return evidence[key][field]

    def days(key):
        return [date.fromisoformat(s) for s in re.findall(r'\d{4}-\d{2}-\d{2}', value(key))]

    def money(key, field='observed'):
        return [int(s.replace(',', '')) for s in re.findall(r'\b\d{1,3}(?:,\d{3})+\b', value(key, field))]

    for prefix, n, difference in [('sa_', 8, 71400), ('ink_', 2, 2450)]:
        check(str(n) + ' bidders' in value(prefix + 'open'), 'bidder count')
        visible, contract = money(prefix + 'end')
        minimum, = money(prefix + 'open')
        gap, = money(prefix + 'end', 'interpretation')
        check(contract == minimum and visible - minimum == gap == difference, prefix + 'prices')
    check('7 visible offers' in value('sa_end') and 'sole visible offer' in value('ink_end'), 'row counts')
    filing, = days('sa_open')
    notice, = days('sa_notice')
    signing, = days('sa_end')
    issue, = days('sa_form')
    cutoff, = days('sa_cutoff')
    check(days('sa_priority')[0] < filing < notice < issue < signing < cutoff, 'construction sequence')
    check((cutoff - filing).days == 25 and (cutoff - signing).days == 11, 'construction cutoff')
    check(all(tag in value('sa_parts') for tag in ('3.2(3)', '3.2(4)', '4.2')), 'schedule locator')
    issued, start = days('ink_change')
    draft, invitation = days('ink_index')
    check(issued < start < draft < invitation < days('ink_open')[0], 'SME dates')
    check(all('2 paragraphs' in value(key) for key in ('ink_draft', 'ink_terms')) and
          'paragraph 3' in value('ink_change'), 'paragraph comparison')
    rates = [int(s) for s in re.findall(r'(\d+)%', value('ink_terms'))]
    check(rates == [10, 3] and all(gap * 100 <= minimum * r for r in rates), 'separate price tests')
    ceiling, = money('ink_total')
    balance, = money('ink_total', 'interpretation')
    check(ceiling == 50000000 and ceiling - visible == balance, 'hypothetical ceiling')
    check(money('ink_add') == [ceiling] and money('ink_screen') == [1800000], 'screen comparison')
    check('SMALL' in value('ink_screen') and 'Micro' in value('ink_screen'), 'sample labels')
    for stem, (actual, expected) in digests.items():
        check(actual == expected, stem + ' file changed')
    print('Filing checks passed for 13 sources, 18 observations and 18 tests. Both receipt links remain unverified.')


if __name__=='__main__': main()

def verify48(root):
    from fractions import Fraction as F
    from collections import Counter
    import csv
    from datetime import datetime,timezone,timedelta
    def rows(n):
        with (root/(n+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
    def need(ok,what):
        if not ok:raise ValueError('48 / '+what)
    def bykey(r,key='id'):
        out={a[key]:a for a in r}
        need(len(out)==len(r),'distinct keys')
        return out
    def money(x):return (2*x.numerator+x.denominator)//(2*x.denominator)
    O,A,C,B,Q,W=[rows(n+'48')for n in ['observed','alignment','cohorts','bounds','cases','case_watch']]
    need([len(x)for x in (O,A,C,B,Q,W)]==[548,274,12,6,5,31],'size')
    old=bykey(rows('case_watch47'),'key')
    need(old.keys()==bykey(W,'key').keys(),'watchlist')
    for x in W:
        r=old[x['key']]
        need(r['url']==x['url'] and r['observed_digest']==x['prior_digest']==x['observed_digest'] and x['outcome']=='identical','refresh')
    ids=bykey(rows('lookup47'));data=bykey(A);checks=bykey(rows('agreements'))
    need(set(ids)==set(data),'projects')
    source={(x['id'],x['route']):x for x in O}
    for key,x in data.items():
        r=ids[key]
        need(x['dga_rows']==r['lines']and x['dga_satang']==r['service_satang']and r['kind']==x['kind']and x['fy']==r['fy'],'prior data')
        for role in ('summary','contracts'):
            o=source[key,role]
            need(o['url']=='https://admin-procurement.actai.co/project/'+key+('/contract'if role=='contracts'else '')and o['fy']==r['fy'],'source')
            need((o['result']=='available'and len(o['digest'])==64)or(o['result']=='HTTP 404'and role=='summary'and o['digest']=='not returned'),'retained')
        a=x['act_satang'];b=x['act_raw_satang'];g=x['dga_satang']
        need((a=='unknown')==(source[key,'summary']['result']=='HTTP 404'),'unknown summary')
        need((b=='unknown')==(int(x['act_rows'])==0),'empty rows')
        summary='unavailable'if a=='unknown'else 'reported zero'if int(a)==0 else 'same'if a==g else 'different'
        contract='empty'if not int(x['act_rows'])else 'different scope'if x['act_rows']!='1'or x['dga_rows']!='1'else 'reported zero'if int(b)==0 else 'same'if b==g else 'different'
        need(summary==x['summary']and contract==x['line'],'amount classification')
        if x['act_timestamp']!='unknown':
            need(x['act_timestamp'].endswith('Z')and datetime.fromisoformat(x['act_timestamp'].replace('Z','+00:00')).astimezone(timezone(timedelta(hours=7))).date().isoformat()==x['act_day'],'date conversion')
        if contract=='same':need(x['act_day']==x['dga_day'],'comparable dates')
        y=checks.get(key)
        need(x['print_satang']==(y['contract_satang']if y and y['scope']!='member'else'unknown'),'printed value')
    need(len({(x['population'],x['route'])for x in C})==len(C),'groups')
    for s in C:
        name,k=s['population'],s['route']
        sub=[x for x in A if {'all':True,'single':x['dga_rows']=='1','multiple':x['dga_rows']!='1','works':x['kind']=='works','other':x['kind']!='works','printed':x['print_satang']!='unknown'}[name]]
        counts=Counter(x[k]for x in sub)
        eligible=[x for x in sub if x[k]=='same'and x['print_satang']!='unknown']
        val=[len(sub),counts['same']+counts['different'],counts['same'],counts['different'],counts['unavailable'],counts['empty'],counts['reported zero'],counts['different scope'],len(eligible),sum(x['dga_satang']==x['print_satang']for x in eligible)]
        need(val==[int(s[n])for n in 'tested comparable same different missing empty zero different_scope print_tests print_equal'.split()],'denominators')
    before=bykey(rows('cases47'))
    need(set(before)==set(bykey(Q)),'examples')
    for x in Q:
        i=x['id']
        for key in 'act_satang act_updated_utc act_raw_satang line summary'.split():need(x[key]==data[i][key],'comparison')
        for key in 'service_satang print_satang second_satang opening_satang'.split():need(x[key]==before[i][key],'examples')
    terms=rows('estimate_lines')
    ledger=bykey(rows('korat_transfer34'),'asset')
    u=next(x for x in rows('amount_timing34')if x['period']=='2023-04' and x['asset']=='office'and x['baseline']=='apr_open')
    need(len({(x['id'],x['scope'])for x in B})==6,'bound cases')
    for z in B:
        i=z['id'];bua=i=='61077369414'
        need(bua or i=='63107292670','case')
        amounts={int(x['component']):F(x['rate_satang'])*F(x['quantity'])*F(x['factor'])for x in terms if x['id']==i}
        length={'office':1,'plus_storage_parking':4 if bua else 3,'full_building_group':5 if bua else 4}[z['scope']]
        need(len(amounts)==22 and list(map(int,z['rows'].split()))==list(range(1,length+1)),'line group')
        group=sum(amounts[n] for n in range(1,length+1))
        floor=int(ledger['office']['debit_satang'])-int(before['61067298418']['print_satang'])if bua else int(u['gross_change_satang'])
        cap=int(ledger['electrical']['debit_satang'])
        high=F(cap)/amounts[18] if bua else F(1)
        low=F(floor)/group
        need(low>high and group==100*F(z['group_baht'])and floor==int(z['office_floor_satang']),'bounds')
        need(money(low*100000000)==F(z['min_pct'])*1000000 and money(high*100000000)==F(z['max_pct'])*1000000,'percentages')
        need(money(floor-high*group)==int(z['floor_less_at_cap_satang']),'shortfall')
        need(money(group*int(before[i]['award_satang'])/sum(amounts.values()))==int(z['scaled_satang']),'offer scale')
        if bua:
            moved=F(floor+cap)/(group+amounts[18])
            need(money(amounts[18]*low-cap)==int(z['outside_satang'])and money(amounts[18]*moved-cap)==int(z['move_to_office_satang']),'classification sensitivity')
    print('PASS 548 routes, 274 comparisons, 12 cohort rows, six accounting scenarios and 31 source rechecks')
if __name__=='__main__':
    from pathlib import Path
    verify48(Path(__file__).resolve().parent)

"""Check the publication calendars and filing evidence offline, including under Python -BO."""
import csv
import hashlib
import io
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path else Path(__file__).resolve().parent
    if not (root / 'filing_sources48.csv').exists() and (root / 'data').is_dir():
        root = root / 'data'

    def check(ok, reason):
        if not ok:
            raise ValueError(reason)

    digests = {}

    def table(stem, fields, count, expected):
        raw = (root / ('filing_' + stem + '48.csv')).read_bytes()
        reader = csv.DictReader(io.StringIO(raw.decode('utf-8')), strict=True)
        check(reader.fieldnames == fields.split(), stem + ' headers')
        rows = {}
        for row in reader:
            check(None not in row and all(v and v == v.strip() for v in row.values()), stem + ' cell')
            check(all(not v.startswith(('=', '+', '-', chr(64))) for v in row.values()), stem + ' formula')
            check(all(not re.search(r'\d{12,}', v) for k, v in row.items() if k != 'sha256'), stem + ' number')
            key = row[reader.fieldnames[0]]
            check(key not in rows, stem + ' duplicate')
            rows[key] = row
        check(len(rows) == count, stem + ' count')
        digests[stem] = (hashlib.sha256(raw).hexdigest(), expected)
        return rows

    sources = table('sources', 'source_key source_role public_url sha256 byte_count locator scope',
                    14, '0268139b6bda3fabb59413252b9510e4f28f1142db52d2a828d9a150c6f88ba0')
    evidence = table('evidence', 'evidence_key source_key project_id locator observed interpretation limit',
                    19, '03bc7e73597568dcd0877661f679cc5e0d81e9d0cda337dc6d5a7cb8bf9aa99d')
    tests = table('tests', 'test_key project_id evidence_key test_description outcome missing_record',
                    19, '3cbcf50d2c76a6c32621b065ce53346864fb237f01db495e93e24ae7184b40cf')
    check(set(sources) == {e['source_key'] for e in evidence.values()}, 'source coverage')
    check(set(evidence) == {t['evidence_key'] for t in tests.values()}, 'test coverage')
    check(len({s['sha256'] for s in sources.values()}) == len(sources), 'duplicate source bytes')
    for key, row in sources.items():
        u = urlsplit(row['public_url'])
        check(u.scheme == 'https' and u.netloc.endswith(('.go.th', '.or.th', '.ac.th')), 'source host')
        query = {'sa_index': 'StartRow=9&_NextRow=9',
                 'sa_dga': 'project_id=62087576777&year=2562',
                 'ink_dga': 'project_id=66037298094&year=2566'}
        check(u.query == query.get(key, '') and not (u.fragment or u.username or u.password), 'source URL')
        check(re.fullmatch('[a-f0-9]{64}', row['sha256']) and int(row['byte_count']) > 0, 'source metadata')
        if key.endswith('_open') or key in ('old', 'guide'):
            check('Portal only' in row['scope'] and 'archived' in row['scope'], 'portal scope')

    for pid, prefix, links in [
        ('62087576777', 'sa_', dict(terms='sa_terms', dga='sa_dga', index='sa_index',
                                   open='sa_open', example='old', calendar='prime', window='reg',
                                   copy='reg', zip='old', status='old')),
        ('66037298094', 'ink_', dict(terms='ink_terms', invite='ink_invite', index='ink_index',
                                    dga='ink_dga', open='ink_open', calendar='hol', window='reg',
                                    example='guide', fields='guide'))]:
        for tail, source in links.items():
            key = prefix + tail
            check(key in evidence and 'check_' + key in tests, 'record key')
            e, t = evidence[key], tests['check_' + key]
            check(e['project_id'] == t['project_id'] == pid, key + ' project')
            check(e['source_key'] == source and t['evidence_key'] == key, key + ' linkage')

    def value(key, field='observed'):
        return evidence[key][field]

    def days(key):
        return [date.fromisoformat(s) for s in re.findall(r'\d{4}-\d{2}-\d{2}', value(key))]

    def amounts(key):
        return [int(s.replace(',', '')) for s in re.findall(r'\b\d{1,3}(?:,\d{3})+\b', value(key))]

    def count(start, stop, holidays=(), include_start=False):
        check(start < stop, 'date order')
        candidates = (start + timedelta(days=i) for i in range(int(not include_start), (stop - start).days))
        return sum(d.weekday() < 5 and d not in holidays for d in candidates)

    for k, n, band in [('sa_', 8, 5), ('ink_', 2, 12)]:
        announce, bid = days(k + 'terms')
        check(days(k + 'dga') == [announce] and days(k + 'open') == [bid], 'date reconciliation')
        check(f'{n} bidders' in value(k + 'open') and '16:30' in value(k + 'open'), 'closing summary')
        lo, hi = amounts(k + 'window')
        project, = amounts(k + 'dga')
        check(lo < project <= hi and f'at least {band} working days' in value(k + 'window'), 'budget band')

    first, last, bid, review = days('sa_example')
    check(count(first, bid) == 6 and count(first, bid, include_start=True) == 7, 'older screen count')
    check('with 6 days' in value('sa_example') and (review - bid).days == (bid - last).days == 1,
          'older screen sequence')
    check(days('sa_zip') == [first] and '20:54:57' in value('sa_zip') and '14 items' in value('sa_zip'),
          'archive example')
    start, stop = days('sa_terms')
    listing, award = days('sa_index')
    before, after = days('sa_calendar')
    check(before < start < listing < stop < award < after, 'area sequence')
    check((listing - start).days == 5, 'listing difference')
    check([count(x, stop, include_start=inc) for inc in (False, True) for x in (start, listing)] ==
          [5, 2, 6, 3], 'area date alternatives')
    check('5 weekdays' in value('sa_window', 'interpretation') and
          'or 2' in value('sa_window', 'interpretation'), 'area calendar wording')

    apr6, apr13, apr15, apr17, may4, may5 = days('ink_calendar')
    check((apr15 - apr13).days == 2 and (may5 - may4).days == 1, 'holiday intervals')
    holidays = {apr6, apr13, apr13 + timedelta(days=1), apr15, apr17, may4, may5}
    first, last, bid, review = days('ink_example')
    check((review - bid).days == (bid - last).days == 1, 'later screen sequence')
    check(count(first, bid, holidays) == 5 and count(first, bid, holidays, True) == 6 and
          'with 5 days' in value('ink_example'), 'later screen count')
    upper, lower = days('ink_fields')
    check(lower == review and (lower - upper).days == 8 and value('ink_fields').count('E17') == 2,
          'panel-specific dates')
    start, stop = days('ink_terms')
    draft, listed, award = days('ink_index')
    check(days('ink_invite') == [start, stop] and draft < listed == start == bid < stop < award,
          'invitation reconciliation')
    check(start < may4 < may5 < stop and count(start, stop) == 14 and
          count(start, stop, holidays) == 12 and count(start, stop, holidays, True) == 13,
          'toner calendar')
    check('14 weekdays' in value('ink_window', 'interpretation') and
          'gives 12' in value('ink_window', 'interpretation'), 'toner calendar wording')
    for stem, (actual, expected) in digests.items():
        check(actual == expected, stem + ' file changed')
    print('Filing checks passed for 14 sources, 19 observations and 19 tests. Both receipt links remain unverified.')


if __name__=='__main__': main()

def verify49(root):
    """Recalculate project coverage and date bands, branch nets and timing tests.
    The source responses are represented by hashes. No network is used here.
    """
    import csv
    from datetime import date
    from collections import Counter,defaultdict
    def read(n):
        with (root/(n+'.csv')).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
    def need(x,s):
        if not x:raise ValueError('49 / '+s)
    def key(items,k):
        a={r[k]:r for r in items}
        need(len(a)==len(items),'duplicates')
        return a
    R,P,G,B,T,W=[read(n+'49')for n in ('status_sources','status_pairs','status_groups','branches','timing','case_watch')]
    ref=key(read('benchmark'),'id');ob=key(read('case_watch48'),'key')
    need([len(z)for z in [R,P,B,T,W]]==[1391,695,10,9,31],'table sizes')
    need(key(W,'key').keys()==ob.keys(),'recheck keys')
    for z in W:
        o=ob[z['key']];need(z['url']==o['url']and z['prior_digest']==z['observed_digest']==o['observed_digest']and z['outcome']=='identical','recheck')
    reports=read('service_returns')
    raw={(r['id'],r['fy']):r for r in reports}
    need(len(raw)==696,'response count')
    src={(r['id'],r['fy'],r['source']):r for r in R}
    need(len(src)==1391,'response key')
    for (i,y),r in raw.items():
        s=src[i,y,'DGA']
        need(s['digest']==r['response_sha256']and s['response']=='available'and s['url']=='https://api-govspending.data.go.th/api/get/egp/project_detail?project_id='+i+'&year='+y,'DGA response')
    old={r['id']:r for r in read('observed48')if r['route']=='summary'}
    lines=defaultdict(list)
    for s in read('service_contracts'):lines[s['id']].append(s)
    need(key(P,'id').keys()==ref.keys() and len(lines)==695,'project grain')
    for r in P:
        i=r['id'];a=ref[i];s=src[i,r['fy'],'ACT'];ll=lines[i]
        need(s['url']=='https://admin-procurement.actai.co/project/'+i and s['response'] in ['available','HTTP 404'],'ACT address')
        need((s['response']=='available')==(len(s['digest'])==64)==(r['act_project']!='unavailable'),'state')
        if i in old:need(s['digest']==old[i]['digest'],'earlier summary')
        need(a['method']==r['method']and a['fy']==r['fy']and a['source']==r['origin']and (i in old)==(r['register']=='yes'),'identity')
        split='|'in r['fy'];n=len(ll)
        need(n==int(r['rows'])and r['dga_project']==('two labels'if split else raw[i,r['fy']]['status_label']),'fiscal grain')
        desc='two fiscal years'if split else 'multiple rows'if n!=1 else 'reversed'if ll[0]['finish']<ll[0]['signed']else 'in order'
        need(r['scope']==desc,'scope')
        if n==1:need(all(r[v]==ll[0][v]for v in ('signed','finish'))and r['dga_contract']==ll[0]['line_state'],'record')
        days=str((date(2026,12,30)-date.fromisoformat(r['finish'])).days) if desc=='in order'else'outside'
        W0='unknown'if r['act_updated_utc']=='unknown'else 'outside'if desc!='in order'else 'before end'if r['act_updated_utc']<r['finish']else 'at or after end'
        need(days==r['age_days']and r['update_window']==W0,'elapsed days')
    groups=key(G,'population')
    expected={'all':P}
    for k in ['register','method','origin','act_project']:
        for flag in {r[k]for r in P}:expected[k+' '+flag]=[r for r in P if r[k]==flag]
    for t in [0,365,730,1095,1825]:expected['over '+str(t)+' days']=[r for r in P if r['age_days']!='outside'and int(r['age_days'])>t]
    need(groups.keys()==expected.keys(),'cohorts')
    for tag,group in expected.items():
        a=Counter(t['act_project']for t in group);b=Counter(t['dga_project']for t in group)
        ordered=[t for t in group if t['scope']=='in order'];elapsed=[t for t in ordered if int(t['age_days'])>0]
        c=Counter(t['dga_contract']for t in elapsed);d=Counter(t['update_window']for t in ordered)
        want=[len(group),len(group)-a['unavailable'],a['progress'],a['ended'],a['po'],a['unavailable'],b['progress'],b['ended'],b['two labels'],len(ordered),len(elapsed),c['progress'],c['ended'],d['before end'],d['at or after end']]
        need(want==[int(groups[tag][k])for k in 'tested available act_progress act_ended act_po missing dga_progress dga_ended split_year in_order past past_progress past_ended updated_before updated_after'.split()],'cohort '+tag)
    amount=lambda r,k:int(r[k+'_satang'])
    for z in B:
        vals=[int(z[k])for k in ('bua_close_satang','si_khio_close_satang')if z[k]]
        need(vals and sum(vals)==amount(z,'visible_sum'),'branch balance')
        net=amount(z,'july_debit')-amount(z,'july_credit')
        need(net==amount(z,'july_net')and net-sum(vals)==amount(z,'net_less_visible'),'net movement')
    need(sum(amount(r,'net_less_visible')==0 for r in B)==7,'all asset classes')
    subset=[v for v in B if v['asset']in ('office','other_buildings','structures','office_equipment','electrical')]
    need(len(subset)==5 and sum(amount(v,'july_net')for v in subset)==906429858 and all(amount(v,'net_less_visible')==0 for v in subset),'five categories')
    # All amounts in satang. Dates are scenario inputs, with inclusive September days.
    def rounded(v):return (2*v+9125)//18250
    for z in T:
        g=amount(z,'high_gross')-amount(z,'low_gross')
        t=amount(z,'high_accum')-amount(z,'high_ytd')-amount(z,'low_accum')+amount(z,'low_ytd')
        need(g==amount(z,'gross_change')==363692711 and t==amount(z,'prior_change')==438420,'stock difference')
        need((int(z['basis_days']),int(z['life_years']))==(365,25),'assumed life')
        day=lambda k:(date(2022,10,1)-date.fromisoformat(z[k+'_date'])).days if z[k+'_date']else 0
        a,b=day('early'),day('late')
        x,y=amount(z,'early'),amount(z,'late')
        need(x+y==g and a==int(z['early_days'])and b==int(z['late_days']),'timing allocation')
        for mode,ans in [('once',rounded(x*a+y*b)),('separate',rounded(x*a)+rounded(y*b))]:
            need(ans==amount(z,mode)and ans-t==amount(z,mode+'_minus_observed'),'timing rounding')
    hit=solutions=double=0
    for a in range(2,23):
        for b in range(1,a):
            step=2*(a-b);lo=max(1,-(-((2*t-1)*9125-2*g*b)//step));hi=min(g-1,((2*t+1)*9125-2*g*b-1)//step)
            if hi>=lo:
                hit+=1;solutions+=hi-lo+1
                double+=any(rounded(v*a)+rounded((g-v)*b)==t for v in range(lo,hi+1))
    need((hit,solutions,double)==(120,133859,120),'date pairs')
    print('PASS 695 projects, 696 fiscal entries, 1391 service checks, ten asset classes, 231 date pairs and 31 refreshes')
if __name__=='__main__':
    from pathlib import Path
    verify49(Path(__file__).resolve().parent)

"""Check the annual coverage and historical appeal evidence offline, including under Python -BO."""
import csv
import hashlib
import io
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path else Path(__file__).resolve().parent
    if not (root / 'filing_sources49.csv').exists() and (root / 'data').is_dir():
        root = root / 'data'

    def check(ok, reason):
        if not ok:
            raise ValueError(reason)

    digests = {}

    def table(stem, fields, count, expected):
        raw = (root / ('filing_' + stem + '49.csv')).read_bytes()
        reader = csv.DictReader(io.StringIO(raw.decode('utf-8')), strict=True)
        check(reader.fieldnames == fields.split(), stem + ' headers')
        rows = {}
        for row in reader:
            check(None not in row and all(v and v == v.strip() for v in row.values()), stem + ' cell')
            check(all(not v.startswith(('=', '+', '-', chr(64))) for v in row.values()), stem + ' formula')
            check(all(not re.search(r'\d{12,}', v) for k, v in row.items() if k != 'sha256'), stem + ' number')
            key = row[reader.fieldnames[0]]
            check(key not in rows, stem + ' duplicate')
            rows[key] = row
        check(len(rows) == count, stem + ' count')
        digests[stem] = (hashlib.sha256(raw).hexdigest(), expected)
        return rows

    sources = table('sources', 'source_key source_role public_url sha256 byte_count locator scope',
                    16, 'c7a8a0c9c72e3d7782cc9f685f1286030c74538fbe01566ab5a1615958436df6')
    evidence = table('evidence', 'evidence_key source_key project_id locator observed interpretation limit',
                    22, '83184d78adca84917d50330528b08c1b5ec760de7f93c9d7a31656405826c9a1')
    tests = table('tests', 'test_key project_id evidence_key test_description outcome missing_record',
                    22, 'b3b5ffabf3348acc6345fef7a3149c4ef6ebb1615d1950d121885ab2ca5e1eb8')
    check(set(sources) == {e['source_key'] for e in evidence.values()}, 'source coverage')
    check(set(evidence) == {t['evidence_key'] for t in tests.values()}, 'test coverage')
    check(len({s['sha256'] for s in sources.values()}) == len(sources), 'duplicate source bytes')
    for key, row in sources.items():
        u = urlsplit(row['public_url'])
        check(u.scheme == 'https' and u.netloc.endswith(('.go.th', '.or.th', '.ac.th')), 'source host')
        query = {'sa_index': 'StartRow=9&_NextRow=9',
                 'ink_dga': 'project_id=66037298094&year=2566'}
        check(u.query == query.get(key, '') and not (u.fragment or u.username or u.password), 'source URL')
        check(re.fullmatch('[a-f0-9]{64}', row['sha256']) and int(row['byte_count']) > 0, 'source metadata')
        if key.endswith(('_open','_end')) or key == 'clarify':
            check('Portal only' in row['scope'] and 'archived' in row['scope'], 'portal scope')

    for pid, prefix, links in [
        ('62087576777', 'sa_', dict(open='sa_open', end='sa_end', annual='excise62',
                                   form='c124', appendix='c124', dates='c185', notice='sa_notice',
                                   listing='sa_index', revision='c209')),
        ('66037298094', 'ink_', dict(open='ink_open', end='ink_end', sole='c453', faq='clarify',
                                    index='exindex', filter='annual', annex='excise66', summary='annual',
                                    pdf='excise66', sum='annual', row='annual', serial='annual',
                                    contract='ink_dga'))]:
        for tail, source in links.items():
            key = prefix + tail
            check(key in evidence and 'check_' + key in tests, 'record key')
            e, t = evidence[key], tests['check_' + key]
            check(e['project_id'] == t['project_id'] == pid, key + ' project')
            check(e['source_key'] == source and t['evidence_key'] == key, key + ' linkage')

    def val(key, field='observed'):
        return evidence[key][field]

    def days(key, field='observed'):
        return [date.fromisoformat(s) for s in re.findall(r'\d{4}-\d{2}-\d{2}', val(key, field))]

    def amounts(key, field='observed'):
        return [int(s.replace(',', '')) for s in re.findall(r'\b\d{1,3}(?:,\d{3})+\b', val(key, field))]

    def counts(key):
        return list(map(int, re.findall(r'\b[0-9]+\b', val(key))))

    def seventh(start):
        remaining = 7
        for i in range(1, 13):
            when = start + timedelta(days=i)
            if when.weekday() < 5:
                remaining -= 1
                if remaining == 0:
                    return when

    for k, count, difference in [('sa_', 8, 71400), ('ink_', 2, 2450)]:
        opening, = amounts(k + 'open')
        visible, agreement = amounts(k + 'end')
        gap, = amounts(k + 'end', 'interpretation')
        check(visible - opening == gap == difference and agreement == opening, k + ' price comparison')
        check(str(count) + ' bidders' in val(k + 'open'), k + ' opening count')
    check('อธ 1' in val('sa_form') and 'อธ 2' in val('sa_dates'), 'earlier roles')
    check('appellant form as อธ 1' in val('sa_revision') and 'agency report as อธ 2' in val('sa_revision'),
          'later roles')
    signed, = days('sa_end')
    for key, offset in [('sa_notice', 1), ('sa_listing', 0)]:
        anchor, = days(key)
        expected, = days(key, 'interpretation')
        check(seventh(anchor) == expected == signed - timedelta(days=offset), 'weekday illustration')
    check(signed < days('ink_contract')[0] < days('sa_revision')[0], 'form transition')

    total, specific, selection, ebid, market = counts('ink_filter')
    s, t, u, v, headline = counts('ink_summary')
    first, last, visible_rows, distinct = counts('ink_annex')
    check(first + last == specific == visible_rows == 163 and distinct == 162, 'annex counts')
    check(sum([specific, selection, ebid, market]) == total == headline == s + t + u + v == 223,
          'annual counts')
    check(total - specific == 60 and (specific-s, selection-t, ebid-u, market-v) == (1,0,-1,0),
          'method reconciliation')
    check('60 rows' in val('ink_filter','interpretation') and 'row 94' in val('ink_filter','interpretation'),
          'saved filter')
    check(amounts('ink_pdf')[0] - amounts('ink_sum')[0] == 200 and
          '200' in val('ink_sum','interpretation'), 'category figures')
    budget, contract = amounts('ink_row')
    check(contract == amounts('ink_open')[0] and budget - contract == 17450 and
          amounts('ink_row','interpretation') == [17450], 'annual row')
    dates = days('ink_serial')
    reference = days('ink_contract')
    serials = counts('ink_serial')[:2]
    check(len(dates) == len(reference) == len(serials) == 2, 'date coverage')
    check(dates == [date(1899,12,30) + timedelta(days=x) for x in serials], 'serial interpretation')
    check([x.replace(year=x.year+57) for x in dates] == reference and
          reference[1] - reference[0] == dates[1] - dates[0] == timedelta(days=30), 'year comparison')
    for stem, (actual, expected) in digests.items():
        check(actual == expected, stem + ' file changed')
    print('Filing checks passed for 16 sources, 22 observations and 22 tests. Both receipt links remain unverified.')


if __name__=='__main__': main()

def compare50(source):
    from collections import Counter
    key=lambda r:(r['fy'],r['method'])
    groups=sorted(set(map(key,source)))
    def row(year,method,rs):
        c=Counter()
        for r in rs:
            a=r['register']
            c[a]+=1
            c[a+'_'+('unknown' if r['act_project']=='unavailable' or r['dga_project']=='two labels' else 'same' if r['act_project']==r['dga_project'] else 'other')]+=1
        return dict(year=year,method=method,total=len(rs),**{k:c[k] for k in 'yes yes_same yes_other yes_unknown no no_same no_other no_unknown'.split()},support='shared' if c['yes'] and c['no'] and '|' not in year else 'separate')
    out=[row(y,m,[r for r in source if key(r)==(y,m)]) for y,m in groups]
    common={(r['year'],r['method']) for r in out if r['support']=='shared'}
    for k in ('all','shared','without four','by end'):
        subset=[r for r in source if k=='all' or key(r) in common and (k=='shared'
        or k=='without four' and r['id'] not in ['61077369414','63107292670','62087576777','66037298094']
        or k=='by end' and r['update_window']=='at or after end')]
        out.append(row(k,'total',subset))
    return [{k:str(v) for k,v in x.items()} for x in out]
def compare_checks50(folder):
    import csv
    from fractions import Fraction as Q
    def read(n):
        with (folder/(n+'.csv')).open(encoding='utf-8') as f:return list(csv.DictReader(f))
    def ensure(b):
        if not b:raise ValueError('Release 50 comparison failed')
    ref=read('status_pairs49')
    table=read('strata50')
    ensure(len(ref)==695==len(set(i['id'] for i in ref)) and table==compare50(ref))
    parts=[x for x in table if x['support']=='shared' and x['method']!='total']
    for z in table:
        ensure(sum(int(z[i]) for i in ['yes','no'])==int(z['total']))
        for side in ['yes','no']:
            ensure(sum(int(z[side+'_'+r])for r in ['same','other','unknown'])==int(z[side]))
    def rate(z,a,upper):
        return Q(int(z[a+'_same'])+upper*int(z[a+'_unknown']),int(z[a]))
    def bounds(b):
        return [sum(int(z['total'])*(rate(z,'yes',int(h))-rate(z,'no',int(not h)))for z in b)/sum(int(z['total']) for z in b)for h in (False,True)]
    print('Shared method and year cells',len(parts),'common-weight bounds in percentage points',[round(100*x,3)for x in bounds(parts)])
    print('All, unadjusted', [round(100*x,3)for x in bounds(table[-4:-3])])
    checks=read('case_watch50')
    ensure(len(checks)==31)
    for x,y in zip(checks,read('case_watch49'),strict=True):
        ensure(x['outcome']=='identical' and x['prior_digest']==x['observed_digest']==y['observed_digest'] and all(x[k]==y[k]for k in ['key','url','role']) and x['checked_utc']>=y['checked_utc'])
if __name__=='__main__':
    import pathlib as _pl50
    compare_checks50(_pl50.Path(__file__).resolve().parent)
def construction50(root):
    """Replay four scenario tables. Published blocks are modeled gross figures.
    Formula numbering follows the Budget Bureau handbook, pp. 18–20. The
    separate comparison amount is the May 2023 area ledger debit, p. 9.
    No project attribution, eligibility decision or date of acceptance follows.
    """
    import csv, math
    from decimal import Decimal
    from datetime import date, timedelta

    def need(ok, why):
        if not ok:
            raise ValueError('Construction 50: ' + str(why))

    def load(key):
        with (root / (key+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            return list(csv.DictReader(f))

    def compare(name,header,expected):
        with (root / (name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            lines=list(csv.reader(f))
        need(lines[0]==header.split() and len(lines)==1+len(expected),name+' table shape')
        for i,(got,val) in enumerate(zip(lines[1:],expected),1):
            need(got==list(map(str,val)),name+' record '+str(i))

    # Extract coefficients by meaning and cross-check the published ordering.
    sections=['1','2.1','3.4','3.5','3.6','3.7']
    weights=['I15 C10 M40 S10','I10 E40 F20','I10 C35 M10 S15',
             'I20 C15 M15 S15','I10 C15 M20 S25','I10 C5 M20 S40']
    constants=[25,30,30,35,30,25]
    labels=['Building','Earthwork','Reinforced concrete road',
            'Reinforced concrete pipes and manholes',
            'Reinforced concrete structures and bank protection','Steel structures']
    rules={x['section']:x for x in load('k_rules')}
    for i,s in enumerate(sections):
        r=rules[s]
        need((r['label'],int(r['constant']),r['variable_weights'])==
             (labels[i],constants[i],weights[i]),'formula '+s)
    rates={r['month']:{k:int(Decimal(r[k])*10)for k in 'ICMSEF'} for r in load('k_months')}
    def factors(month,base):
        a,c,m,s,e,f=[rates[month][q]*1000//rates[base][q] for q in 'ICMSEF']
        return [250+15*a//100+c//10+4*m//10+s//10,
                300+a//10+4*e//10+2*f//10,
                300+a//10+35*c//100+m//10+15*s//100,
                350+a//5+15*c//100+15*m//100+15*s//100,
                300+a//10+15*c//100+m//5+s//4,
                250+a//10+c//20+m//5+4*s//10]
    def charge(gross,excess):
        v=gross*excess
        return v//1000+int(v%1000>=500)
    blocks=[];counts=[];arithmetic=[];splits=[]
    B,U='61077369414','63107292670'
    periods=load('progress')
    amounts=load('amount_bounds')
    for k in (B,U):
        progress=next(r for r in periods if r['id']==k)
        quote=next(r for r in load('registers') if r['id']==k)
        price=next(r for r in load('contract_prices38') if r['id']==k)
        base=quote['submission_date'][:7]
        first,due,last=(progress[key][:7] for key in ('start','end','delivered'))
        months=sorted(u for u in rates if first<=u<=last)
        need((base,first,due,last,len(months))==
             (('2018-08','2018-09','2019-09','2019-10',14) if k==B else
              ('2021-03','2021-05','2022-04','2022-09',17)),'date window '+k)
        records=[a for a in amounts if a['id']==k]
        w=[int(a['chosen_satang'])for a in records]
        t=[a['period']for a in records]
        need(len(w)==(7 if k==B else 9) and sum(w)==int(price['print_satang'])==
             int(progress['contract_satang']) and t==sorted(t) and t[-1]==last,'block totals '+k)
        goal=int(price['dga_satang'])-sum(w) if k==B else 17787744
        need(goal==(8592683 if k==B else 17787744),'comparison amount')
        table={m:factors(m,base) for m in months}
        def marginal(q):
            return max(0,960-q) if k==B else max(0,q-1040)
        def rule(m,j,cap):
            q=table[m][j]
            return marginal(min(q,table[due][j]) if cap and m>due else q)
        for i,m in enumerate(t):
            need(int(records[i]['block'])==i+1,'block order')
            h=rule(m,0,0)
            blocks.append([k,i+1,m,w[i],*table[m],h,charge(w[i],h)])

        # Except for blocks 1 and 7, every charge is a multiple of a common unit.
        common=[g for i,g in enumerate(w) if i not in (0,6)]
        unit=math.gcd(*common)//1000
        need(unit>0 and all(v%(1000*unit)==0 for v in common),'residue unit')
        actual={marginal(q)for fs in table.values()for q in fs}
        for text,pool in [('observed_rates',actual),('all_integer_rates',range(max(actual)+1))]:
            rem=[(goal-charge(w[0],x)-charge(w[6],y))%unit for x in pool for y in pool]
            need(0 not in rem,'residue exclusion')
            arithmetic.append([k,text,unit,len(pool),max(pool),len(rem),rem.count(0),
                               min(min(r,unit-r)for r in rem)])

        # Reverse reachable sums. Identical labels can have the same amount.
        for mode in ('recorded','ordered'):
            for n in (1,4,6):
                for cap in (0,1):
                    labels=n**len(w)
                    if mode=='ordered':
                        labels*=math.comb(len(w)+len(months)-2,len(w)-1)
                    sets={last:{0}}
                    for i in reversed(range(len(w))):
                        prev={};suffix=set()
                        for m in reversed(months):
                            suffix.update(sets.get(m,()))
                            if (i==len(w)-1 and m!=last) or (mode=='recorded' and m!=t[i]):
                                continue
                            partial=set()
                            for q in {rule(m,j,cap)for j in range(n)}:
                                delta=charge(w[i],q)
                                partial.update(a+delta for a in suffix)
                            prev[m]=partial
                        sets=prev
                    sums=set().union(*sets.values())
                    need(goal not in sums,'whole-block exclusion')
                    nearest=min(sums,key=lambda a:(abs(a-goal),a))
                    counts.append([k,mode,n,cap,format(labels,','),len(sums),min(sums),max(sums),nearest,
                                   goal,nearest-goal,0])
        for block,alt,cap in ([(7,5,0)]if k==B else [(6,1,0),(7,1,1),(8,1,1),(9,1,1)]):
            j=block-1;g=w[j]
            other=sum(charge(v,rule(t[i],0,cap))for i,v in enumerate(w)if i!=j)
            a=rule(t[j],0,cap);b=rule(t[j],alt,cap)
            need(a!=b and min(a,b)==0,'split monotonicity')
            def total(x):
                return other+charge(g-x,a)+charge(x,b)
            # Increasing search variable is the amount at the positive rate.
            def cut(threshold):
                left,right=1,g
                while left<right:
                    p=(left+right)//2
                    if total(p if b else g-p)<threshold:left=p+1
                    else:right=p
                return left
            lo,hi=cut(goal),cut(goal+1)-1
            if not b:lo,hi=g-hi,g-lo
            x=(lo+hi)//2
            need(0<lo<=hi<g and total(lo-1)!=goal and total(hi+1)!=goal and
                 all(total(z)==goal for z in range(lo,hi+1)),'split witness')
            splits.append([k,block,t[j],cap,'steel' if alt==5 else 'earth',a,b,g,other,lo,hi,
                           x,g-x,total(x),hi-lo+1])
    compare('blocks50','id block period gross_satang building_milli earth_milli road_milli pipe_milli structure_milli steel_milli marginal_milli modeled_satang',blocks)
    compare('counter50','id months formulas cap assignments distinct_sums minimum_satang maximum_satang nearest_satang target_satang error_satang matches',counts)
    compare('arithmetic50','id set step_satang rates max_milli pairs exact closest_satang',arithmetic)
    compare('split50','id block period cap building_milli alternative_milli gross_satang other_blocks_satang alternative_low_satang alternative_high_satang alternative_satang building_satang matched_satang choices alternative',[r[:4]+r[5:]+r[4:5] for r in splits])
    print('Construction checks passed for 16 blocks, 24 comparisons, 4 residue tests and 5 split examples.')
if __name__=='__main__': construction50(_pl50.Path(__file__).resolve().parent)
"""Check the annual price controls and document coverage offline, including under Python -BO."""
import csv
import hashlib
import io
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path else Path(__file__).resolve().parent
    if not (root / 'filing_sources50.csv').exists() and (root / 'data').is_dir():
        root = root / 'data'

    def check(ok, reason):
        if not ok:
            raise ValueError(reason)

    digests = {}

    def table(stem, fields, count, expected):
        raw = (root / ('filing_' + stem + '50.csv')).read_bytes()
        reader = csv.DictReader(io.StringIO(raw.decode('utf-8')), strict=True)
        check(reader.fieldnames == fields.split(), stem + ' headers')
        rows = {}
        for row in reader:
            check(None not in row and all(v and v == v.strip() for v in row.values()), stem + ' cell')
            check(all(not v.startswith(('=', '+', '-', chr(64))) for v in row.values()), stem + ' formula')
            check(all(not re.search(r'\d{12,}', v) for k, v in row.items() if k != 'sha256'), stem + ' number')
            key = row[reader.fieldnames[0]]
            check(key not in rows, stem + ' duplicate')
            rows[key] = row
        check(len(rows) == count, stem + ' count')
        digests[stem] = (hashlib.sha256(raw).hexdigest(), expected)
        return rows

    sources = table('sources', 'source_key source_role public_url sha256 byte_count locator scope',
                    17, 'c38ffdc41950db8e5ae8d104cea447c48b3aa3452fdb1c5e757f59d24745814e')
    evidence = table('evidence', 'evidence_key source_key project_id locator observed interpretation limit',
                    23, 'e60ecf355c0d26db41bb5b500e2981c2fbd641a0feb55d1203344083eae3bc60')
    tests = table('tests', 'test_key project_id evidence_key test_description outcome missing_record',
                    23, 'e590f4c9db3fd22efc9113daee8ce3cde7c3caf7f5244aca27a1e5bf72dc54ad')
    check(set(sources) == {e['source_key'] for e in evidence.values()}, 'source coverage')
    check(set(evidence) == {t['evidence_key'] for t in tests.values()}, 'test coverage')
    check(len({s['sha256'] for s in sources.values()}) == len(sources), 'duplicate source bytes')
    for key, row in sources.items():
        u = urlsplit(row['public_url'])
        check(u.scheme == 'https' and u.netloc.endswith(('.go.th', '.or.th', '.ac.th')), 'source host')
        query = {'d86': 'project_id=66027390503&year=2566',
                 'd171': 'project_id=65117381255&year=2566',
                 'd83': 'project_id=66017233653&year=2566',
                 'd75': 'project_id=65107094274&year=2566'}
        check(u.query == query.get(key, '') and not (u.fragment or u.username or u.password), 'source URL')
        check(re.fullmatch('[a-f0-9]{64}', row['sha256']) and int(row['byte_count']) > 0, 'source metadata')
        if key.endswith(('_open','_end')):
            check('Portal only' in row['scope'] and 'archived' in row['scope'], 'portal scope')

    for pid, prefix, links in [
        ('62087576777', 'sa_', dict(open='sa_open', end='sa_end', index='ita63',
                                   scope='scope62', actual='excise62', precision='excise62',
                                   month='skr', route='reg', circular='c49', policy='policy62')),
        ('66037298094', 'ink_', dict(open='ink_open', end='ink_end', cells='annual', table='excise66',
                                    formula='annual', split='annual', model='annual', market='d86',
                                    specific='d171', repeat='d83', pair='d75', difference='excise66',
                                    savings='excise66'))]:
        for tail, source in links.items():
            key = prefix + tail
            check(key in evidence and 'check_' + key in tests, 'record key')
            e, t = evidence[key], tests['check_' + key]
            check(e['project_id'] == t['project_id'] == pid, key + ' project')
            check(e['source_key'] == source and t['evidence_key'] == key, key + ' linkage')

    def val(key, field='observed'):
        return evidence[key][field]

    def day(key):
        return date.fromisoformat(re.search(r'\d{4}-\d{2}-\d{2}', val(key))[0])

    def amounts(key, field='observed'):
        strings = re.findall(r'\b\d{1,3}(?:,\d{3})+(?:\.\d{2})?\b', val(key, field))
        return [Decimal(x.replace(',', '')) for x in strings]

    def calc(key):
        return amounts(key, 'interpretation')

    for k, count, difference in [('sa_', 8, 71400), ('ink_', 2, 2450)]:
        opening, = amounts(k + 'open')
        visible, agreement = amounts(k + 'end')
        gap, = calc(k + 'end')
        check(visible - opening == gap == difference and agreement == opening, k + ' price comparison')
        check(str(count) + ' bidders' in val(k + 'open'), k + ' opening count')
    first, other, whole = amounts('sa_scope')
    actual, purchases, hires = amounts('sa_actual')
    allocated, row_sum, printed = amounts('sa_precision')
    check(first + other == whole and actual == purchases + hires, 'FY2562 totals')
    check(first == printed and printed - row_sum == Decimal('0.50') and
          allocated == Decimal('16405400.50'), 'FY2562 precision')
    check('12 months' in val('sa_month') and 'first 7' in val('sa_month'), 'monthly coverage')
    check(day('sa_circular') < day('sa_end') < date(2020,6,1), 'document chronology')
    check(amounts('sa_end')[1] > amounts('sa_route')[0], 'threshold')

    numeric, = amounts('ink_cells')
    extra, = calc('ink_cells')
    ebid, selection, specific, market = amounts('ink_table')
    check(numeric + extra == ebid and sum(amounts('ink_table')) == calc('ink_table')[0], 'table 3')
    term, result = amounts('ink_formula')
    check(numeric + market == term and term + extra == result, 'summary constants')
    new_specific, new_market = amounts('ink_split')
    check(amounts('ink_market') == [market] and amounts('ink_specific') == [new_market], 'method checks')
    check(specific - new_market == new_specific and ebid + market == result, 'fixed-price allocation')
    check(result + selection + new_specific + new_market == calc('ink_table')[0], 'summary total')
    check('22 e-bidding, 38 selection, 162 specific-method and 1 e-market' in val('ink_split') and
          '21, 38, 163 and 1' in val('ink_split','interpretation'), 'method counts')
    n = 21 + 38 + 163 + 1
    check(f'{n*3} one-row' in val('ink_model') and amounts('ink_model') == [n*(n-1)//2 * 9],
          'assignment counts')
    check('row 86 moves to e-bidding and row 171 to e-market' in val('ink_model','interpretation')
          and calc('ink_model') == [opening], 'scenario scope')
    a, b, c = amounts('ink_repeat')
    check(a == c and b == 14965000, 'one-agreement project')
    check(sum(amounts('ink_pair')) == calc('ink_pair')[0], 'two-agreement project')
    page2, page5 = amounts('ink_difference')
    check(page5 == ebid and page2 - result == 200 and page2 - ebid == market + 200,
          'published category difference')
    budget, spending, saving = amounts('ink_savings')
    check(spending == specific and budget - spending == -calc('ink_savings')[0] and
          saving != budget - spending, 'specific-method comparison')
    for stem, (actual, expected) in digests.items():
        check(actual == expected, stem + ' file changed')
    print('Filing checks passed for 17 sources, 23 observations and 23 tests. Both receipt links remain unverified.')


if __name__=='__main__': main(_pl50.Path(__file__).resolve().parent)

def work51(root):
    from fractions import Fraction as F
    from collections import Counter
    import csv
    def rows(key):
        with (root/(key+'.csv')).open(encoding='utf-8')as f:return list(csv.DictReader(f))
    lines=rows('estimate_lines');payments=rows('blocks50')
    aliases={'building':'1','earth':'2.1','paving':'3.4','pipe':'3.5','steel':'3.7'}
    due={(r['id'],r['formula']):int(r['due'])for r in rows('k_ranges')if r['base_is_submission']=='1'}
    def group(a,j,scheme):
        if a:
            if j>=13:return 'outside'
            if j in (7,8):return 'paving'
            if j in (9,10,11):return 'pipe'
            if scheme=='stress' and j in (2,3,5,6,12):return 'steel'
        else:
            if j in (17,18,21,22):return 'outside'
            if j in (11,12,13):return 'paving'
            if j in (14,15,16):return 'pipe'
            if j==5:return 'earth'
            if scheme=='stress' and j in (3,4,6,19):return 'steel'
        return 'building'
    def margins(pid,scheme,total):
        details=[r for r in lines if r['id']==pid]
        w=[F(r['quantity'])*F(r['rate_satang'])*F(r['factor']) for r in details]
        quota=[x*total/sum(w)for x in w]
        base=[int(x)for x in quota]
        for j in sorted(range(len(w)),key=lambda i:base[i]-quota[i])[:total-sum(base)]:base[j]+=1
        parts=Counter()
        for r,v in zip(details,base):
            j=int(r['component'])
            t=group(pid.startswith('61'),j,scheme)
            parts[t]+=v
            yield [pid,scheme,j,r['label'],r['quantity'],r['rate_satang'],r['factor'],v,t]
    for pid in ['61077369414','63107292670']:
        a=pid.startswith('61')
        pp=[r for r in payments if r['id']==pid]
        gross=[int(r['gross_satang'])for r in pp]
        total=sum(gross)
        gap=next(int(r['dga_minus_print_satang'])for r in rows('contract_prices38') if r['id']==pid)
        for scheme in ('core','stress'):
            items=list(margins(pid,scheme,total))
            parts=Counter()
            for row in items:parts[row[-1]]+=row[-2]
            for mode in ['observed','freeze','lower']:
                def coeff(t,r):
                    if t=='outside':return 0
                    cur=int(r[('road' if t=='paving'else t)+'_milli']);lim=due[pid,aliases[t]]
                    if r['period']>('2019-09'if a else '2022-04'):
                        if mode=='freeze':cur=lim
                        if mode=='lower':cur=min(cur,lim)
                    return max(960-cur,0)if a else max(cur-1040,0)
                names=[k for k in ('building','earth','outside','pipe','paving','steel') if k in parts]
                mat=[[coeff(t,r)for r in pp]for t in names]
                yield pid,scheme,mode,gap,8592683 if a else 17787744,items,names,[parts[t]for t in names],gross,mat

def verify_allocations51(root):
    """Independently check row/column sums and optimality via residual cycles."""
    import csv
    def require(b,label='Allocation check failed'):
        if not b:raise ValueError(label)
    def table(stem):
        with (root/(stem+'51.csv')).open()as f:return list(csv.DictReader(f))
    def compare(stem,data):
        rows=table(stem)
        require([list(z.values())for z in rows]==[list(map(str,t))for t in data],stem)
    actual=table('flows');item_rows=[];bounds=[];size=0
    for pid,scheme,mode,gap,target,items,names,R,C,M in work51(root):
        if mode=='observed':item_rows.extend(items)
        opt=[];witness=[]
        for kind,sign in [('min',1),('max',-1)]+([('match1',0),('match2',0)] if pid.startswith('63')else []):
            m,n=len(R),len(C)
            data=[row for row in actual if (row['id'],row['scheme'],row['mode'],row['goal'])==(pid,scheme,mode,kind)]
            size+=len(data)
            X=[[0]*n for i in range(m)]
            for t in data:
                i=names.index(t['work']);j=int(t['block'])-1
                require(0<=j<n and X[i][j]==0 and int(t['milli'])==M[i][j])
                X[i][j]=int(t['satang']);require(X[i][j]>0)
            require(list(map(sum,X))==R and list(map(sum,zip(*X)))==C)
            if not sign:
                require(sum(x*y for w,z in zip(X,M)for x,y in zip(w,z))==1000*target and X not in witness)
                witness.append(X)
                continue
            # A better transportation plan would give a negative-cost residual cycle.
            dist=[[0 if i==j else 10**6 for j in range(m+n)]for i in range(m+n)]
            for i in range(m):
                for j in range(n):
                    dist[i][m+j]=M[i][j]*sign
                    if X[i][j]:dist[m+j][i]=-M[i][j]*sign
            for k in range(n+m):
                for i in range(n+m):
                    for j in range(n+m):dist[i][j]=min(dist[i][j],dist[i][k]+dist[k][j])
            require(all(dist[i][i]==0 for i in range(n+m)),'Improving allocation found')
            opt.append(sum(x*y for w,z in zip(X,M) for x,y in zip(w,z)))
        lo,hi=opt
        require(lo<=hi)
        bounds.append([pid,scheme,mode,sum(C),gap,target,lo//1000,(hi+999)//1000,'below' if hi<target*1000 else 'above' if lo>target*1000 else 'inside'])
    require(len(actual)==size and len(bounds)==12)
    compare('items',item_rows);compare('bands',bounds)
    print('PASS item budgets, 12 bounds and 24 optimal transportation plans and 12 exact debit matches')
def documents51(root):
    import csv,re
    def ensure(flag):
        if not flag:raise ValueError('Monthly records or recheck failed')
    def read(k):
        with (root/(k+'.csv')).open(encoding='utf-8')as f:return list(csv.DictReader(f))
    T=read('reports51')
    expected=[f'{m//12}-{m%12+1:02}' for a,b in [(2019*12+8,2021*12),(2022*12+7,2024*12)]for m in range(a,b)]
    ensure([x['month']for x in T]==expected)
    for k in ['page_url','report_url','page_sha256','sha256']:
        ensure(len({x[k]for x in T})==33)
    for row in T:
        ensure(row['page_url'].startswith('https://www.bb.go.th/topic-detail.php?')and row['report_url'].startswith('https://www.bb.go.th/download.php?id='))
        ensure(row['route']==('OCR only'if row['native_chars']=='0'else 'text and OCR'))
        ensure(all(re.fullmatch('[0-9a-f]{64}',row[k])for k in ['page_sha256','sha256']))
    for batch,n in [(T[:16],[30,481,15]),(T[16:],[46,836,9])]:
        ensure([sum(int(r[k])for r in batch) for k in ['pages','listed','agency_matches','project_matches','amount_matches']]+[sum(x['route']=='OCR only'for x in batch)]==n[:2]+[0,0,0,n[2]])
    ensure(len(read('sources51'))==8 and len(read('case_watch51'))==31)
    for v,w in zip(read('case_watch51'),read('case_watch50'),strict=True):
        ensure(all(v[k]==w[k] for k in ('key','role','url','observed_digest'))and v['outcome']=='identical'and v['prior_digest']==v['observed_digest'] and v['checked_utc']>=w['checked_utc'])
    for i in read('drafts'):
        if i['id'] in ('61077369414','63107292670'):
            ensure([row['sha256'] for row in read('sources51')if row['key']==i['id']]==[i['source_sha256']])
    print('PASS 33 indexed monthly reports, 76 pages, 1317 listed matters, 31 byte rechecks. Counts do not establish absence.')
if __name__=='__main__':
    from pathlib import Path as _P51
    _base51=_P51(__file__).resolve().parent
    verify_allocations51(_base51)
    documents51(_base51)

"""Verify public filing tables, fixed-quantity comparisons and limitations offline."""
import csv
import hashlib
import io
import re
import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path is not None else Path(__file__).resolve().parent
    if not (root / "filing_sources51.csv").exists() and (root / "data").is_dir():
        root = root / "data"

    def check(condition, reason):
        if not condition:
            raise ValueError(reason)

    digests = {}

    def read(stem, fields, size, digest):
        raw = (root / ("filing_" + stem + "51.csv")).read_bytes()
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8")), strict=True)
        check(reader.fieldnames == fields.split(), stem + " headers")
        rows = {}
        for row in reader:
            check(None not in row, stem + " extra column")
            for field, value in row.items():
                check(value and value == value.strip() and value[0] not in "=+-" + chr(64), stem + " cell")
                check(not any(ord(c) < 32 or ord(c) == 64 for c in value), stem + " unsafe cell")
                if field != "sha256":
                    check(not re.search(r"[0-9]{12,}", value), stem + " long number")
            key = row[reader.fieldnames[0]]
            check(re.fullmatch("[a-z][a-z0-9_]*", key) and key not in rows, stem + " key")
            rows[key] = row
        check(len(rows) == size, stem + " size")
        digests[stem] = (hashlib.sha256(raw).hexdigest(), digest)
        return rows

    sources = read("sources", "source_key source_role public_url sha256 byte_count locator scope", 10,
                   "b1636c6a4e9f897cf04e96927dc4e291cd1b2d4c101f367b7a65a1c576df92dd")
    facts = read("evidence", "evidence_key source_key project_id locator observed interpretation limit", 16,
                 "8a36466915b1d542792fc7bf709f645780c92229094aeca943807b91165ccc84")
    tests = read("tests", "test_key project_id evidence_key test_description outcome missing_record", 16,
                 "642d4635ef25a1f891d959e262b16b569a8e385a8cd378463d70f2b9c890b5a9")
    check(set(sources) == {f["source_key"] for f in facts.values()}, "source coverage")
    check(set(facts) == {t["evidence_key"] for t in tests.values()}, "test coverage")
    check(len(sources) == len({v["sha256"] for v in sources.values()}), "duplicate source")
    for key, src in sources.items():
        url = urlsplit(src["public_url"])
        check(url.scheme == "https" and not url.query and not url.fragment, "link")
        if key.endswith(("_open", "_end")):
            check(url.netloc == "process5.gprocurement.go.th" and url.path == "/egp-agpc01-web/announcement",
                  "register portal")
            check("Portal only" in src["scope"] and "archived" in src["scope"], "portal scope")
        else:
            check(url.netloc == "www.excise.go.th", "source domain")
        check(re.fullmatch("[0-9a-f]{64}", src["sha256"]) and int(src["byte_count"]) > 0, "file record")
    for prefix, pid, links in [
        ("sa_", "62087576777", dict(open="sa_open", end="sa_end", security="saorig", split="saorig",
                                    break_="saorig", news="procure", trial="trial")),
        ("ink_", "66037298094", dict(open="ink_open", end="ink_end", basket="ref66", reading="ref66",
                                     mix="ref67", nine="ref67", joint="ref67", scope="ref67", award="award67"))]:
        for tail, source in links.items():
            key = prefix + tail.rstrip("_")
            check(key in facts and "check_" + key in tests, "record key")
            data, test = facts[key], tests["check_" + key]
            check(data["project_id"] == test["project_id"] == pid, "project " + key)
            check(data["source_key"] == source and test["evidence_key"] == key, "link " + key)

    def text(key):
        return facts[key]["observed"]

    def numbers(key, field="observed"):
        return [Decimal(m.replace(",", "")) for m in re.findall(r"\b\d{1,3}(?:,\d{3})+(?:\.\d\d)?\b", facts[key][field])]

    def derived(key):
        return numbers(key, "interpretation")

    for prefix, entries, delta in [("sa_", 8, 71400), ("ink_", 2, 2450)]:
        minimum, = numbers(prefix + "open")
        visible, price = numbers(prefix + "end")
        difference, = derived(prefix + "end")
        check(minimum == price and visible - minimum == difference == delta, "stage comparison")
        check(str(entries) + " bidders" in text(prefix + "open") and
              "shows " + str(entries-1) + " offer" in text(prefix + "end"), "stage counts")
    base, = numbers("sa_open")
    security, excess = derived("sa_security")
    check(security * 20 == base and security - excess == derived("sa_end")[0], "contract security")
    first, rest = derived("sa_split")
    check(first * 5 == base * 2 and first + rest == base, "conditional payment split")
    check("Page 7 ends mid-sentence" in text("sa_break") and "10.3" in text("sa_break"), "scan continuity")
    for key in ("sa_news", "sa_trial"):
        check("HTTP 200" in text(key) and "test with 0 links" in text(key), "regional scope")

    black, colour = numbers("ink_basket")
    unit, colour_unit, amount = derived("ink_basket")
    check(black == unit * 700 and colour == colour_unit * 650 and black + 3*colour == amount, "first inquiry")
    bb, bc, cb, cc = numbers("ink_reading")
    words, = derived("ink_reading")
    check(words - bc == 326750, "second yellow reading")
    later = numbers("ink_nine")
    projected = [b*500/700 + c*1800/650 for b,c in [(black,colour),(bb,bc),(cb,cc)]]
    check(projected == derived("ink_nine") and len(later) == 3, "quantity conversion")
    check(sum(a == b for a in projected for b in later) == 1 and projected[2] - later[1] == 500, "nine tests")
    black_change, colour_change, total_change = derived("ink_mix")
    check(unit*200 == black_change and colour_unit*150 == colour_change, "mix contributions")
    check(amount - later[0] == total_change == black_change+colour_change, "mix bridge")
    check(numbers("ink_mix") == [later[0]], "first later quote")

    # x is the black unit price, y is the sum of the three colour unit prices.
    det = 700*600 - 650*500
    counts = [0, 0, 0]
    for earlier in (minimum, visible):
        for quote in later:
            x = Fraction(int(600*earlier - 650*quote)*100, det)
            y = Fraction(int(700*quote - 500*earlier)*100, det)
            check(700*x+650*y == 100*earlier and 500*x+600*y == 100*quote, "joint equations")
            if x < 0:
                counts[1] += 1
            elif y > 0 and (x.denominator != 1 or y.denominator != 1):
                counts[0] += 1
            else:
                counts[2] += 1
    check(counts == [4,2,0] and "Of 6 tests, 4" in facts["ink_joint"]["interpretation"] and
          "2 require a negative" in facts["ink_joint"]["interpretation"], "joint outcomes")
    combined, = derived("ink_scope")
    check(sum(numbers("ink_scope")) == combined and numbers("ink_scope")[0] == later[0], "combined inquiry")
    check(combined - numbers("ink_award")[0] == derived("ink_award")[0] == 56500, "award comparison")
    for stem, (actual, expected) in digests.items():
        check(actual == expected, stem + " contents")
    print("Filing checks passed for 10 sources, 16 observations and 16 tests. Both receipt links remain unverified.")


if __name__=='__main__': main(_base51)

def thresholds52(kind,amounts):
    if kind!='works':return 'outside'
    if len(amounts)!=1:return 'multiple'
    value=amounts[0]
    return 'unknown'if value<=0 else 'above' if value>5000000000 else 'within'

def controls52(scope,ledger):
    from collections import Counter
    observed={(r['area'],r['period'],r['account']):r for r in ledger}
    def period(area):return sorted(set(r['period']for r in ledger if r['area']==area))
    def series(area,acct):
        return [observed[area,t,acct] for t in period(area)]
    def pos(area,acct,side):
        return [int(r[side+'_satang']) for r in series(area,acct)if r['state']=='visible']
    x=[]
    def add(k,n,v,u,desc):
        x.append([k,str(n),str(v),u,desc])
    works=[a for a in scope if a['kind']=='works']
    singles=[a for a in works if a['lines']=='1']
    for status in ['within','above','multiple','unknown']:
        add('works_'+status,len(works),sum(a['band']==status for a in works),'fiscal entries','Classified by service row count and value only')
    for status in ['retained','other']:
        batch=[r for r in singles if r['register']==status]
        add('register_'+status,len(batch),sum(r['band']=='within'for r in batch),'fiscal entries','Single rows within threshold')
    add('works_unique',len(works),len({r['id'] for r in works}),'projects','Do not sum repeated fiscal entries')
    def querykey(area,id):
        return next(int(r['amount_satang'])for r in scope if r['id']==id)
    for i in ['61077369414','63107292670']:
        add('margin_'+i,1,5000000000-querykey('A',i),'satang','Threshold minus service amount')
    k=pos('Khorat','earlier_balance','credit')
    amt=8592683
    add('old_peak',len(k),max(k),'satang','Largest single month in the selected old balance account')
    add('old_total',len(k),sum(k),'satang','Total credit over fiscal year')
    add('old_unallocated',len(k),sum(k)-amt,'satang','Arithmetic remainder if entire difference used this account')
    add('old_august',len(k)-1,sum(k[:-1]),'satang','Credits through August')
    windows=[sum(k[a:b])for a in range(len(k))for b in range(a+1,len(k)+1)]
    add('old_windows',len(windows),sum(t>=amt for t in windows),'windows','Contiguous month sums at least the difference')
    add('old_equal',len(windows),windows.count(amt),'windows','Contiguous month sums equal to the difference')
    add('old_november',1,int(observed['Khorat','2019-11','earlier_balance']['credit_satang']),'satang','November old balance credit')
    add('fine_november',1,int(observed['Khorat','2019-11','other_fines']['credit_satang']),'satang','Other fines are a distinct account')
    R=series('Udon','construction_compensation')
    h=[v for v in R if v['state']=='visible']
    add('expense_visible',len(R),len(h),'months','No value imputed for an absent line')
    add('expense_once',len(h),sum(int(r['debit_satang'])for r in h),'satang','Total of displayed debits only')
    add('expense_quiet',len(h),sum(int(r['debit_satang'])==int(r['credit_satang'])==0 for r in h),'months','Both flows displayed at zero')
    add('expense_naive',len(h),sum(int(r['closing_satang']) for r in h),'satang','Erroneous result from summing monthly balances')
    non=[r for r in series('Udon','central_transfer')if r['state']=='visible']
    add('central_peak',len(non),max(int(r['credit_satang'])for r in non),'satang','Credit volume in the largest displayed month')
    c=17787744
    for acct,what in [('central_transfer','central'),('internal_transfer','internal'),('external_payables','suppliers')]:
        may=observed['Udon','2023-05',acct]
        m=int(may['credit_satang'])
        add('may_'+what,1,m,'satang','Displayed office credit')
        add('excess_'+what,1,m-c,'satang','Credit less office compensation debit')
    for acct,k in [('internal_transfer','internal'),('construction_compensation','expense'),('earlier_balance','old')]:
        r=series('Khorat'if k=='old'else 'Udon',acct)
        shifts=[int(b['opening_satang'])-int(a['closing_satang'])for a,b in zip(r,r[1:]) if a['state']==b['state']=='visible']
        add('breaks_'+k,len(shifts),sum(i!=0 for i in shifts),'boundaries','Changes across monthly snapshots')
        add('net_'+k,len(shifts),sum(shifts),'satang','Signed net of changes across adjacent snapshots')
    return x

def check_reports52(directory):
    from collections import Counter,defaultdict
    import csv,re
    def need(b,k):
        if not b:raise ValueError('Edition 52: '+k)
    def read(k):
        with (directory/(k+'.csv')).open(encoding='utf-8')as f:return list(csv.DictReader(f))
    T=read('scope52');R=read('ledger52')
    keyed=lambda rows:{(r['id'],r['fy']):r for r in rows}
    projects=keyed(T);prior=keyed(read('service_returns'))
    need(len(projects)==len(T)==696 and projects.keys()==prior.keys(),'population')
    contracts=defaultdict(list)
    for r in read('service_contracts'):contracts[r['id'],r['fy']].append(int(r['value_satang']))
    regs=keyed(read('lookup47'));counts=Counter()
    for k,r in projects.items():
        a=contracts[k]
        need(len(a)==int(r['lines'])and sum(a)==int(r['amount_satang'])==int(prior[k]['line_satang']),'line sums')
        need(r['sha256']==prior[k]['response_sha256'] and thresholds52(r['kind'],a)==r['band'],'response')
        if k in regs:need(regs[k]['kind']==r['kind'],'earlier type')
        need((r['register']=='retained')==(k[0] in {z[0] for z in regs}),'register')
        counts[r['band']]+=1
    need(counts==Counter(within=167,above=4,multiple=1,outside=524),'threshold distribution')
    source={r['key']:r for r in read('sources52')}
    need(len(source)==27 and len(read('basis52'))==11,'references')
    for r in read('basis52'):need(r['source']in source,'document link')
    for r in source.values():need(re.fullmatch('[0-9a-f]{64}',r['sha256']) and r['url'].startswith('https://'),'source register')
    for name,prefix in [('korat_sources34','B'),('amount_sources34','U')]:
        for r in read(name):
            tag=prefix+r['key']
            if tag in source:
                need(source[tag]['url']==r['url']and source[tag]['sha256']==r['sha256'],'monthly hash')
    need(len(R)==96==len({(r['area'],r['period'],r['account']) for r in R}),'ledger grain')
    for r in R:
        need(r['source']in source and r['source'][1:]==r['period']and r['area']==source[r['source']]['role'],'month link')
        values=[r[k+'_satang']for k in ['opening','debit','credit','closing']]
        if r['state']=='not displayed':
            need(values==['NA']*4 and r['page']=='NA','missing line');continue
        a,d,c,z=map(int,values)
        need(int(r['page'])>0 and d>=0 and c>=0 and a+d-c==z and r['state']=='visible','signed balance')
    out=controls52(T,R)
    need(out==[list(row.values())for row in read('checks52')],'control results')
    need(len(read('case_watch52'))==31,'repeat count')
    for t,u in zip(read('case_watch52'),read('case_watch51'),strict=True):
        need(t['prior_digest']==t['observed_digest']==u['observed_digest'] and t['outcome']=='identical'and t['checked_utc']>=u['checked_utc'] and all(t[k]==u[k]for k in ['url','role','key']),'repeat check')
    print('PASS 696 fiscal entries, 172 construction projects, 96 account slots, 34 checks and 31 repeat responses')
if __name__=='__main__':
    from pathlib import Path as _dir52
    check_reports52(_dir52(__file__).resolve().parent)

"""Verify public filing tables, fixed-quantity comparisons and limitations offline."""
import csv
import hashlib
import io
import re
import sys
from datetime import date
from itertools import product
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path is not None else Path(__file__).resolve().parent
    if not (root / "filing_sources52.csv").exists() and (root / "data").is_dir():
        root = root / "data"

    def check(condition, reason):
        if not condition:
            raise ValueError(reason)

    digests = {}

    def read(stem, fields, size, digest):
        raw = (root / ("filing_" + stem + "52.csv")).read_bytes()
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8")), strict=True)
        check(reader.fieldnames == fields.split(), stem + " headers")
        rows = {}
        for row in reader:
            check(None not in row, stem + " extra column")
            for field, value in row.items():
                check(value and value == value.strip() and value[0] not in "=+-" + chr(64), stem + " cell")
                check(not any(ord(c) < 32 or ord(c) == 64 for c in value), stem + " unsafe cell")
                if field != "sha256":
                    check(not re.search(r"[0-9]{12,}", value), stem + " long number")
            key = row[reader.fieldnames[0]]
            check(re.fullmatch("[a-z][a-z0-9_]*", key) and key not in rows, stem + " key")
            rows[key] = row
        check(len(rows) == size, stem + " size")
        digests[stem] = (hashlib.sha256(raw).hexdigest(), digest)
        return rows

    sources = read("sources", "source_key source_role public_url sha256 byte_count locator scope", 20,
                   "609a3969ef46a9a4f581d2ca26f9f5b2570a40c44c81db3910ecdc00055adb34")
    facts = read("evidence", "evidence_key source_key project_id locator observed interpretation limit", 24,
                 "299d102fe460f40accadfd192020edebbad9647c9d589887cf07a68a3d58ba42")
    tests = read("tests", "test_key project_id evidence_key test_description outcome missing_record", 24,
                 "4bb3bf39651578045020767e5fd81eaa5b5bf86bdf471a343893557e90aaa37b")
    check(set(sources) == {f["source_key"] for f in facts.values()}, "source coverage")
    check(set(facts) == {t["evidence_key"] for t in tests.values()}, "test coverage")
    check(len(sources) == len({v["sha256"] for v in sources.values()}), "duplicate source")
    for key, src in sources.items():
        url = urlsplit(src["public_url"])
        check(url.scheme == "https" and not url.fragment and (not url.query or key=="dga22"), "link")
        if key.endswith(("_open", "_end")):
            check(url.netloc == "process5.gprocurement.go.th" and url.path == "/egp-agpc01-web/announcement",
                  "register portal")
            check("Portal only" in src["scope"] and "archived" in src["scope"], "portal scope")
        elif key=="dga22":
            check(src["public_url"]=="https://api-govspending.data.go.th/api/get/egp/project_detail?project_id=64127235641&year=2565","DGA public locator")
        else:
            check(url.netloc == "www.excise.go.th", "source domain")
        check(re.fullmatch("[0-9a-f]{64}", src["sha256"]) and int(src["byte_count"]) > 0, "file record")
    for prefix, pid, links in [
        ("sa_", "62087576777", dict(open="sa_open", end="sa_end", scan="housing", terms="housing",
                                    branch="scomp", fence="fence", join="scomp")),
        ("ink_", "66037298094", dict(open="ink_open", end="ink_end", archive="fy64", first="inviteold",
                                     cancel="withdraw", early="oldterms", next="invitenew", changes="newterms",
                                     award="final", record="dga22", rates="refold", repeat="refnew",
                                     target="actualinvite", rule="pricing", words="actualref",
                                     reprice="actualref", combinations="refold"))]:
        for tail, source in links.items():
            key = prefix + tail
            check(key in facts and "check_" + key in tests, "record key")
            data, test = facts[key], tests["check_" + key]
            check(data["project_id"] == test["project_id"] == pid, "project " + key)
            check(data["source_key"] == source and test["evidence_key"] == key, "link " + key)

    def text(key):
        return facts[key]["observed"]

    def numbers(key, field="observed"):
        return [int(x.replace(",", "")) for x in re.findall(r"\b\d{1,3}(?:,\d{3})+\b", facts[key][field])]

    def result(key):
        return numbers(key, "interpretation")

    def when(key):
        return date.fromisoformat(re.search(r"\d{4}-\d{2}-\d{2}",text(key))[0])

    for prefix, count, gap in (("sa_",8,71400),("ink_",2,2450)):
        low, = numbers(prefix+"open")
        visible, agreed = numbers(prefix+"end")
        check(str(count)+" bidders" in text(prefix+"open") and
              str(count-1)+" visible price" in text(prefix+"end"), "opening and visible counts")
        check(low==agreed and visible-low==gap and result(prefix+"end")==[gap],"offer gap")

    check(numbers("sa_scan")==[1653,2338] and "11 image objects, 0 embedded files and 0 page links" in text("sa_scan"),"scan inventory")
    for k,rate in (("sa_terms",40),("sa_branch",60),("sa_fence",20)):
        ref,experience=numbers(k)
        check(ref==2*experience and str(rate)+" percent" in text(k),"prior work and payment")
    housing,=numbers("sa_open")
    check(result("sa_terms")==[housing*40//100] and result("sa_branch")==[housing*20//100],"payment substitution")
    check("5 instalments of 20 percent" in text("sa_fence") and "under 10.2" in text("sa_join"),"clause sequence")
    check(when("ink_rates")==when("ink_repeat") < when("ink_first") < when("ink_cancel")
          < when("ink_next") < when("ink_award") < when("ink_target"),"historical order")
    check(when("ink_record")==when("ink_next") and "2022-03-10" in text("ink_record"),"project dates")
    black,ref=numbers("ink_first")
    check(numbers("ink_next")==[black,ref] and result("ink_first")==[black+3*700],"first quantities")
    check("criteria end at 12" in text("ink_first")
          and all("Item 13" in text(name) for name in ("ink_next","ink_target")),"evidence list")
    check("6.7 to section 7" in text("ink_early") and
          all("10 percent" in text(k) and "3 percent" in text(k) for k in ("ink_rule","ink_changes")),"versions")
    award,=numbers("ink_award")
    check(ref-award==9500 and result("ink_award")==[9500] and numbers("ink_record")==[award,ref],"historic agreement")
    amounts=numbers("ink_rates")
    pairs=list(zip(amounts[::2],amounts[1::2]))
    check(len(pairs)==3 and [x+3*y for x,y in pairs]==result("ink_rates") and result("ink_rates")[0]==ref,
          "three historical schedules")
    check("12 item amounts" in text("ink_repeat") and all(x%black==0 and y%700==0 for x,y in pairs),"box units")
    units=[(x//black,y//700) for x,y in pairs]
    check(result("ink_target")==[700+3*650] and black+3*700-(700+3*650)==450,"changed basket")
    printed,written=numbers("ink_words")
    rate,change=result("ink_words")
    check(printed==650*rate and written==700*rate and written-printed==50*rate==change,"digit and word amounts")
    check(sum(y==written for x,y in pairs)==2,"earlier colours")
    current,opening,listed=numbers("ink_reprice")
    values=[x*700+y*1950 for x,y in units]
    check(visible==listed and low==opening and values==result("ink_reprice") and
          values[-1]==current and not set(values).intersection({opening,listed}),"fixed schedules")
    blacks=sorted({x for x,y in units})
    colours=sorted({y for x,y in units})
    check(numbers("ink_combinations")==blacks+colours,"historical unit set")
    choices=[700*x+650*(a+b+c) for x,a,b,c in product(blacks,colours,colours,colours)]
    check(len(choices)==24 and len(set(choices))==12,"combination count")
    closest,visible_delta=result("ink_combinations")
    check(choices.count(closest)==3 and opening-closest==350 and listed-closest==visible_delta==2800,"closest sum")
    for target in (opening,listed):
        check(min(abs(target-x) for x in choices)==target-closest>0,"nearest distance")
    for name,(actual,expected) in digests.items():
        check(actual==expected,name+" contents")
    print("Filing checks passed for 20 sources, 24 observations and 24 tests. Both receipt links remain unverified.")


if __name__=='__main__': main(_dir52(__file__).resolve().parent)

def derive53(months,ledger,edges):
    out=[]
    def add(name,v,unit,note):
        out.append([name,str(v),unit,note])
    M={r['key']:r for r in months}
    L={(r['key'],r['category']):r for r in ledger}
    def cash(k,c,side):
        return int(L[k,c][side+'_satang'])
    before=int(M['U2022-09']['closing_satang']);after=int(M['U2022-10']['opening_satang'])
    wip=cash('U2022-09','construction in progress','closing')
    for key,val,note in [
        ('udon_before',before,'September signed closing total'),
        ('udon_after',after,'October signed opening total'),
        ('udon_drop',before-after,'Difference in signed totals at fiscal change'),
        ('udon_wip',wip,'September construction in progress'),
        ('udon_residual',before-after-wip,'Residual after removing the earlier construction line'),
        ('udon_rebound',int(M['U2023-10']['opening_satang'])-int(M['U2023-09']['closing_satang']),'Next annual change in signed totals only'),
        ('korat_debit',cash('B2021-01','prior receipts','debit'),'Prior fiscal receipts debit'),
        ('korat_credit',-cash('B2021-01','prior receipts','signed_credit'),'Prior fiscal receipts credit magnitude'),
        ('korat_offset',-cash('B2021-01','treasury transfer','signed_credit'),'Opposite side in the separate transfer line'),
        ('korat_distance',8592683-cash('B2021-01','prior receipts','debit'),'Contract difference less debit')]:
        add(key,val,'satang',note)
    for label,office in [('korat','Khorat'),('udon','Udon')]:
        group=[k for k,r in M.items()if r['scope']==office]
        add(label+'_count',len(group),'months','Report matches the intended office')
        add(label+'_lines',sum(int(M[k]['lines'])for k in group),'rows','Monthly general ledger observations')
        for k in ['monthly','annual','excluded']:
            g=[r for r in edges if r['earlier'][0]==group[0][0] and r['boundary']==k]
            add(label+'_'+k,len(g),'boundaries','Adjacent files in stated period')
            if k=='excluded':continue
            for j in ['common','changed']:
                add(label+'_'+k+'_'+j,sum(int(r[j])for r in g),'line pairs','Common codes or unequal closing and opening values')
            add(label+'_'+k+'_unequal',sum(int(r['changed'])>0 for r in g),'boundaries','At least one common value changes')
        cmp=[v for (k,t),v in L.items()if k in group and t=='compensation'and v['status']=='visible']
        add(label+'_cost_visible',len(cmp),'months','Compensation line visible')
        add(label+'_cost_active',sum(int(t['debit_satang'])>0 for t in cmp),'months','Compensation debit above zero')
        add(label+'_cost_total',sum(int(t['debit_satang'])for t in cmp)if cmp else 'unknown','satang','Visible debits only')
    for coord in ['debit','signed_credit','net']:
        vals=[]
        for k in sorted(k for k in M if k[0]=='B'):
            d=cash(k,'prior receipts','debit');c=-cash(k,'prior receipts','signed_credit')
            vals.append(c-d if coord=='net' else d if coord=='debit'else c)
        windows=[sum(vals[i:j])for i in range(len(vals))for j in range(i+1,len(vals)+1)]
        add(coord+'_equal',windows.count(8592683),'windows','Exact total among 300 contiguous windows')
        add(coord+'_nearest',min(windows,key=lambda n:(abs(n-8592683),n)),'satang','Nearest total across all 300 windows')
        add(coord+'_capable',sum(x>=8592683 for x in windows),'windows','Total at least the contract difference')
    sw=[r for r in edges if r['boundary']=='monthly'and r['earlier'].startswith('U')]
    for flag in ['True','False']:
        g=[r for r in sw if r['zero_switch']==flag]
        add('switch_'+flag,len(g),'boundaries','One signed report total zero and the other nonzero')
        add('switch_changes_'+flag,sum(int(r['changed'])>0 for r in g),'boundaries','At least one common line changes')
    return out

def check_reports53(directory):
    import re,csv
    def need(flag,reason):
        if not flag:raise ValueError('Edition 53: '+reason)
    def read(key):
        with (directory/(key+'.csv')).open(encoding='utf-8') as f:return list(csv.DictReader(f))
    S=read('office_sources53');M=read('monthly53');A=read('movements53');T=read('transitions53')
    bydate={r['key']:r for r in M}
    need(len(S)==len(M)==len(bydate)==79 and set(bydate)==set(r['key'] for r in S),'inventory')
    for x in S:need(re.fullmatch('[0-9a-f]{64}',x['sha256'])and x['url'].startswith('https://www.excise.go.th/'),'source')
    def reconcile(r):
        b,d,c,e=(int(r[f+'_satang'])for f in ('opening','debit','signed_credit','closing'))
        need(b+d+c==e and d>=0>=c,'signed arithmetic')
    for x in M:
        reconcile(x);need(x['key'][1:]==x['period'] and int(x['lines'])>0,'period')
        need((x['scope']=='other unit')==(x['key']=='U2025-10'),'unit')
    need(len(A)==len({(r['key'],r['category'])for r in A})==624,'line coverage')
    for r in A:
        need(bydate[r['key']]['scope']!='other unit','unit skipped')
        if r['status']=='visible':reconcile(r)
        else:need(r['status']=='not displayed'and all(v=='NA' for k,v in r.items()if k.endswith('_satang')or k=='page'),'absent')
    links=[(x,y)for x,y in zip(M,M[1:])if x['key'][0]==y['key'][0]]
    need(len(T)==len(links)==77,'edge count')
    for (a,b),t in zip(links,T):
        need((t['earlier'],t['later'])==(a['key'],b['key']),'edge')
        if 'other unit' in [a['scope'],b['scope']]:
            need(t['boundary']=='excluded'and t['changed']=='NA','exclude both sides')
            continue
        need(t['boundary']==('monthly' if a['fiscal']==b['fiscal']else 'annual'),'year')
        need(int(t['common'])+int(t['departing_lines'])==int(a['lines']) and int(t['common'])+int(t['incoming_lines'])==int(b['lines']),'line counts')
        need(0<=int(t['changed'])<=int(t['common']),'shared rows')
        u,v=int(a['closing_satang']),int(b['opening_satang'])
        need(t['zero_switch']==str((u==0)!=(v==0)),'zero transitions')
        need(v-u==int(t['net_delta_satang'])==int(t['common_delta_satang'])+int(t['incoming_satang'])-int(t['departing_satang']),'change')
    need(derive53(M,A,T)==[list(r.values())for r in read('controls53')],'summary')
    amounts={r['id']:r for r in read('contract_prices38')}
    result={r['test']:r['result']for r in read('controls53')}
    need(result['udon_wip']==result['udon_drop']==amounts['63107292670']['print_satang'],'drop')
    need(int(result['korat_distance'])+int(result['korat_debit'])==int(amounts['61077369414']['dga_minus_print_satang']),'distance')
    need(len(read('case_watch53'))==31,'repeat coverage')
    for v,w in zip(read('case_watch53'),read('case_watch52'),strict=True):
        need(v['prior_digest']==v['observed_digest']==w['observed_digest']and v['outcome']=='identical'and v['checked_utc']>=w['checked_utc']and all(v[k]==w[k] for k in ('key','role','url')),'repeat')
    print('PASS 79 reports, 78 matching office months, 77 adjacent comparisons, 31 repeated sources')
if __name__=='__main__':
    import pathlib as _p53
    check_reports53(_p53.Path(__file__).resolve().parent)

"""Verify public filing tables, display comparisons and limitations offline."""
import csv
import hashlib
import io
import re
import sys
from datetime import date
from itertools import product
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlsplit


def main(path=None):
    root = Path(path) if path is not None else Path(__file__).resolve().parent
    if not (root / "filing_sources53.csv").exists() and (root / "data").is_dir():
        root = root / "data"

    def check(condition, reason):
        if not condition:
            raise ValueError(reason)

    digests = {}

    def read(stem, fields, size, digest):
        raw = (root / ("filing_" + stem + "53.csv")).read_bytes()
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8")), strict=True)
        check(reader.fieldnames == fields.split(), stem + " headers")
        rows = {}
        for row in reader:
            check(None not in row, stem + " extra column")
            for field, value in row.items():
                check(value and value == value.strip() and value[0] not in "=+-" + chr(64), stem + " cell")
                check(not any(ord(c) < 32 or ord(c) == 64 for c in value), stem + " unsafe cell")
                if field not in ("sha256","public_url"):
                    check(not re.search(r"[0-9]{12,}", value), stem + " long number")
            key = row[reader.fieldnames[0]]
            check(re.fullmatch("[a-z][a-z0-9_]*", key) and key not in rows, stem + " key")
            rows[key] = row
        check(len(rows) == size, stem + " size")
        digests[stem] = (hashlib.sha256(raw).hexdigest(), digest)
        return rows

    sources = read("sources", "source_key source_role public_url sha256 byte_count locator scope", 11,
                   "7fc19b538d5dfb22649db6c74574f0798cdc245b2efa8dbcd1d24b297216c556")
    facts = read("evidence", "evidence_key source_key project_id locator observed interpretation limit", 20,
                 "748470aa25a2d392c65d433c4039f7eb621aabac0ac5bfc92af239bec5c98620")
    tests = read("tests", "test_key project_id evidence_key test_description outcome missing_record", 20,
                 "64cf006a260fc917a0f0f30507ca7c5967ce26b0f70d7f229a5213be50460df4")
    check(set(sources) == {f["source_key"] for f in facts.values()}, "source coverage")
    check(set(facts) == {t["evidence_key"] for t in tests.values()}, "test coverage")
    check(len(sources) == len({v["sha256"] for v in sources.values()}), "duplicate source")
    for key,src in sources.items():
        url=urlsplit(src["public_url"])
        check(url.scheme=="https" and not (url.fragment or url.username or url.password),"source protocol")
        if key.endswith(("_open","_end")):
            check(url.netloc=="process5.gprocurement.go.th" and not url.query and "Prior public release" in src["scope"],"portal")
        elif key in {"sadga","inkdga"}:
            query={"sadga":"project_id=62087576777&year=2562","inkdga":"project_id=66037298094&year=2566"}
            check(url.netloc=="api-govspending.data.go.th" and url.query==query[key],"project URL")
        elif key in ("table","manual","early"):
            check(url.netloc=="infocenter.oic.go.th" and url.query==("conid=4453716" if key=="manual" else ""),"library")
        else:
            check(url.netloc in ("qsds.go.th","ddc.moph.go.th") and not url.query,"agency source")
            if key=="ddc":check(url.path=="/uploads/publish/1666420250113051227.pdf","published manual")
        check(re.fullmatch(r"[0-9a-f]{64}",src["sha256"]) and int(src["byte_count"])>0,"source fingerprint")
    for kind,pid,count,delta,links in [
        ("sa","62087576777",8,71400,dict(notify="proc",print="proc",download="early",time="early",expand="early",register="table",approval="table")),
        ("ink","66037298094",2,2450,dict(download="manual",order="manual",times="ddc",checks="ddc",prices="ddc",pass_="table",change="table"))]:
        links.update(open=kind+"_open",end=kind+"_end",dga=kind+"dga")
        for suffix,source in links.items():
            k=kind+"_"+suffix.rstrip("_")
            check(k in facts and "check_"+k in tests,"missing key")
            a,t=facts[k],tests["check_"+k]
            check(a["project_id"]==pid==t["project_id"] and t["evidence_key"]==k and a["source_key"]==source,"linkage "+k)
        op=facts[kind+"_open"]["observed"]
        vis=facts[kind+"_end"]["observed"]
        dga=facts[kind+"_dga"]["observed"]
        check(str(count)+" bidders" in op and str(count)+" listed and "+str(count)+" passed" in op,"conditional population")
        check("removes 0 rows" in facts[kind+"_open"]["interpretation"] and f"{count-1} visible" in vis,"row delta")
        def values(s):
            return [Decimal(x.replace(",","")) for x in re.findall(r"\b\d{1,3}(?:,\d{3})+(?:\.\d+)?\b",s)]
        first,=values(op)
        lowest,agreement=values(vis)
        check(lowest-first==delta and agreement==first and values(dga)==[first],"price controls")
        check(values(facts[kind+"_end"]["interpretation"])==[delta],"difference")
        days=[date.fromisoformat(x) for x in re.findall(r"\d{4}-\d{2}-\d{2}",dga)]
        check(len(days)==2 and days[0]<days[1],"stage chronology")
    def times(k):
        matches=re.findall(r"\b\d\d:\d\d:\d\d(?:\.\d{3})?",facts[k]["observed"])
        return [Decimal(x[:2])*3600+Decimal(x[3:5])*60+Decimal(x[6:]) for x in matches]
    def obs(k):return facts[k]["observed"]
    def calc(k):return facts[k]["interpretation"]
    check("2018-11-22" in obs("sa_notify") and "2019-06-27" in obs("sa_notify"),"FAQ dates")
    a,b,c=times("sa_time")
    check(b<a<c and values(calc("sa_time"))==[a-b] and a-b==Decimal("8042.093"),"buyer sequence")
    x,y,z=values(obs("sa_time"))
    check(x<y<z and values(obs("sa_expand"))==[x,x,y,z] and values(calc("sa_expand"))==[z-x],"approval detail")
    d,e=times("ink_download")
    f,g=times("ink_order")
    check(int(g)==d and int(f)==e and d-e==525 and g-f==Decimal("525.509"),"reversed time order")
    p,q,r=values(obs("ink_order"))
    check(p==r and q-p==14500 and "525.509" in calc("ink_order"),"rental controls")
    h,i,j=times("ink_times")
    check(i<h<j and values(calc("ink_times"))==[h-i,j-i] and h-i==1586 and j-i==4299,"three time controls")
    check("3 reviewed, 1 passing and 2 failing" in obs("ink_checks") and "6 failed checks" in calc("ink_checks"),"checks")
    pairs=[{0,1},{0,2},{1,2}]
    check({len(a|b|c) for a,b,c in product(pairs,repeat=3)}=={2,3},"conditional overlap")
    check(values(obs("ink_prices"))==[1048600] and "each showing" in obs("ink_prices"),"displayed price fields")
    for name,(actual,expected) in digests.items():
        check(actual==expected,name+" content")
    print("Filing checks passed for 11 sources, 20 observations and 20 tests. Both receipt links remain unverified.")


if __name__=='__main__': main(_p53.Path(__file__).resolve().parent)
