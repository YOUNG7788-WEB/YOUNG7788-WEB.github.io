/* Light studies. Rebuilt from measured display colours and moving contours.
   No reference frames, third-party shader, font, image or network request. */
(() => {
  'use strict';
  const data=[{"name":"Parisian Dawn","zh":"巴黎破晓","colors":["f8f2ec","d6a4a8","5e758e","171c24"],"frames":180,"edge":"000000000001010101010909090909201d1e201c3c393a3a355c595857517e7a77746d9e9a959089bcb7b0a8a1d5d0c7bdb5e8e3d8ccc5f5f0e6dbd5f9f6f0e9e6f0f6f4f3f2f7f7f7f7f7fbfbfbfbfbfdfdfdfdfdfefefefefefefefefefe","study":"b4a8af887d8d686d7f616b7a354352232e39171f29181e26b2a8ae8a829271798a445566314252242f3c18202a161e28b3a2a99288945f68793a4c5f2e414f232e39161e28151d24efe9e2eee5dfebdfdbebdbd6ebd9d4e3cfcddbc7c4c0b3b7ebe0daebddd8ead9d5ecd6d2e4ccc9dcc2bfd6bdbcbcacb3e3d6d2e3d3cee3d0cddfc9c6d4bdbbc6b1b2beacaec9b7b95b697c556377525f6e38455426303c171f29161e28171e2675809254677a44586c34465725313e1a232c161e28161e285d6b7b41546736485b313f4e232f3c1a232d161e28151d25f4eee6f1e4deedd9d4e9cdcadcbdbdd4b0b0bf9c9fb2a0a2f0e6e0ecdcd6ead2cee2c6c3dbb8b9dcb3b3bea0a2b1a4a6e7dcd3e1cfccdec5c2d6b9b8d0b0b1cca9aca88c919c92979e9b9f444e5a444d5629343d2630392229331d252f19212ba09ea54854633846532c384725313e222c381d28311b232c7e7e85404c58313c47212b371b252e1a232c171f29161e27f5efe7f1e1dcefd6d1e8c1c1e0b9b9c4a4a6b7a2a68e8b93f0e8e0ecdad4e8cccae0babad4aaacc9a6acc4b1b595929ae7ded7e1cfccdabfbcd0acacc3979ab49499b29fa477747f6c6b723e454d39414b38414a3a424c3b434d3b434d3b434d6a6a703c4650363f49333c48303a442c37422a343e28323d78757e50565b52595e494f543f454c353b43293237262e35f5efe7f1dfdaeccfcde7c3c0e3bcbcd3abb0a7979b696970f0e8e0ebd8d3e6c8c5dcb3b3d5aeb0c29fa5a798a0706e78e6e0d8e0cecad9bbb9c79f9fbe9799b394999d8c9573737a6c6b6f6c6b6f6c6b6f6c6b6f6c6b6f6c6b6f6c6b6f6c6b6f64666e64666e64666e64666e64666e64666e64666e64666e73747b73747b73747b73747b73747b73747b73747b73747bf5efe7f0ded9ebcecce8c5c3e5c1c0d6aeaea190946c696ef0e9e2ecd8d3e4c4c2dbb4b5d4acaec29ea394868e66676fe6e0d9decac6d2b2b2c19c9eba9597aa8c95837c846c6d74"},{"name":"Nordic Winter","zh":"北欧冬日","colors":["eff4f6","9cb8c6","335b5e","0d171c"],"frames":144,"edge":"0000000000010101010109080808081e1816121038302f2d2a554e4e4e4c746e6f706d938d8f918eafa9acaeabc7c2c5c8c4d9d5d7dad5e9e6e8e9e6f3f2f3f3f1f6f5f5f5f5f7f7f7f7f7fbfbfbfbfbfdfdfdfdfdfefefefefefefefefefe","study":"94adb354788032575c27494d2b484d3c4e51121d200c17199ab4ba5d81883a6064305256304a501a2e320e1b1f0c181a94afb567889040656b3a595d1f3b4012262a0d181a0c1719e0eaeddae4e6d9e4e6d1dfe3d3e2e6cbdae0c3d2d8afc2c8d6e2e5d2e0e2d0dfe2cedce2cadadebed0d6b8cad0b2c4cacddadecad9ddc8d7dbc7d6dcb9ccd0aec2cba4b7bea0b6bd4d6d6d2f5457284a4d314b5024393e101f220d181a0c17193d606432565b375a5e304e521b30340e1e210e1a1e0c181a3151573355572e4c501b363c13272b0d1d200d181a0c1719e6eff2dfeaecd2e1e6c7dbe2b6cfd6a8c5ceabc2cc9db6bcdfe9ecd6e3e6c8dae1bcd2d8acc6ce9fbec989a6b0607a81d4dfe1c9d9dcbaced4adc3ca9fbac393b0bc6988935e757d9baeb3465d612e444815292e1123260e1e210c1a1e0c17197489902c474c203a3e162d3113282c1024290e20240d1d1f6a8087182c3112262a0f21230d1d200e1b1f0e1a1e0d181ae8f0f2dbe7e9cbdfe6bbd3dbaac6d293b2bb9cb6c098aeb4e2ebeed2e1e5c2d6dcaac4d093b3be7a9aa486a2aa668085d8e1e4c6d5d9b2c6cd95b2bd7e9daa65848c758d954d666c6f82863c4a4b3645473140412b3a3b263536202f32202f3254686d26363a2034361e32341c3032192d30172a2c172a2c5564690f1c200c1b1f0e1b1f0d1b1f0e1a1f0f191e0f191ee8f0f2d8e6e9c7dbe2b3cdd7afcad49dbbc7839ea573878be2ebeed0dfe4bcd0d69dbac592b0bc7696a0728e964e6269d8e1e4c3d2d8aac1c788a5b07896a264828e6d858b3c4e544a5e634a5e634a5e634a5e634a5e634a5e634a5e634a5e63485c61485c61485c61485c61485c61485c61485c61485c612d3f432d3f432d3f432d3f432d3f432d3f432d3f432d3f43e8eff2d7e6e9c4d8dfb6ced8adc7d19fbcc76d878f51656ae2ebeecfdee3b6cdd59dbac48eadb785a5ae5e797f4c6065d9e2e4c3d2d7a6bcc486a3ad77949f6c8b955b747a283c41"},{"name":"Tokyo Midnight","zh":"东京午夜","colors":["f4e6d2","e59654","1f6e6a","0a1114"],"frames":144,"edge":"0000000000010101010109090908082a261d130b4a44372922696255453e888073645da59e91827bc0b8ab9d97d6cec2b5afe6ddd2c6c1f0eae3dbd7f6f2efebeaf6f5f5f4f4f7f7f7f7f7fbfbfbfbfbfdfdfdfdfdfefefefefefefefefefe","study":"86855e5c6f503c60532249420d2f2c091e1e071214071012a39c786c78573c614e2d544c20403a0d2424081516061214c8b290968e6c4b614818494222433d192d2d091416071214ecdcc2e8d5b6ecd2afefcea8e6c197dfb588d8ac7febbf94ead4b4ead0b0ecceaaefcaa2eac298e2b78adcae80dcb489e3caa9e3c9a8e6c7a3e6c5a1e4c099deba94d5b690cdb5923e6a5d1f4d450f39360b2826071c1b0713150712140710123c685b2c60582050481e44400e282708161808141606121461745d3e685c1a464122433e1e32320b1d1d091416071214f1e0c4f2d6b4f1cba1ecbd8de5ad77e9aa6baf8255d4c3a6f0d8bcefd0acedc69ae7b989e0ac76e2a466c18c54a79073e5ceb2e3c6a3e1bb94dbb184d5a777d39d67c8945ea98a5f929580092826082122081d1d0619190617180914160713157b7c672044401839360a2b2a0a2425092021081c1c071818506b5f58686045554f2639340b1c1d071718061517061113f0e0c6f3d3aff2c797eeb277e0aa6ec6a06daa90697c806bf0dabeeecda8ecbe8fe5aa70d7995abb8e56a8926972745ae5d1b7e3c4a0ddb389d79f6cca894bb07a3f958058827e62484d43091c1d081b1c071b1b071b1a071b1a061a1a061a1a52584c2639382438352035321c3231182e2d122a281129265254462d36352e38352d3634283131202b2a182222152021f1e0c6f2d1adf0c291e9b076e0ae79b8905b86775844493feedbc0efcaa4e9b888da9e62c8945eaf8854827856495042e5d3bae0bf9bdbad81c78c4fb27c469d74427d75575053444a4b3f4a4b3f4a4b3f4a4b3f4a4b3f4a4b3f4a4b3f4a4b3f424a40424a40424a40424a40424a40424a40424a40424a4029332c29332c29332c29332c29332c29332c29332c29332cf2e0c6f2d1adf0bf8de6b07bd9ac79c1915c776c4e4b4a3fefdabfeec9a2e7b37fd49e66c49866a27c4a67624a434a40e4d2b8debd98d5a271bd8652ae7c478b6c3f605b44212d28"},{"name":"California Haze","zh":"加州薄雾","colors":["fce3c4","e08266","6a587b","181722"],"frames":108,"edge":"0000000000010101010108080809081815161816342f323531555153565278747779749a96989a95b9b5b6b7b2d2cfcfcfcae4e1e0dfdaf1efeeede9f8f8f7f6f4f1f5f4f3f6f7f7f7f7f7fafafafafafcfcfcfcfcfefefefefefefefefefe","study":"d0a18ea8706b8460665142553d32402b27311c1b221a1a20c69686a56c6c8c686d5042543c31402826301c1c2218181fbf8c7aa16966835d624e3f50382f3d25242d1b1a2115171ef1d6b8f2d4b5f2ccaef2ccacf2c7a8f4c8a8f1c4a4efc2a2edcaaceac6a8eec4a6e9bc9eecba9ae6b394daa68adba88ce5c1a5e4bda1e6bc9cdeb192d9a78ecf9f86c4957dca9d8785707852445a3b324b32283d221f2d17162015141d14131c725e7050425d423650362c442521321a182316162014141c695965433750382e452d273b221f2d18182116151f14131cf9dcbaf8d1b0f5c3a3f2b795eda787e49477f0ac8bd5a28bf6d2b2f4c7a8edb797eaa88be3987adc886cc6846e9c746aebc9aae7bc9de0a98cdb9b81d68b71cc81669a62568970699d7d753e3a442d2935201d2b1e1a271b1a251818211716208a726e3d3444312c3b262332242130221e2c1e1a261a192579656424202e1f1c281a19251a192418182117172016151ff9ddbbf8cdaef8bd9df4a885f0a384dd9076d19382a48076f6d6b4f4c4a4efb291e89675d4876dc77c6ab682747c6260ebccafe5b99adfa486d28567b26c58ac6e608f645d70595a614f4e4e45482b273127252f24232d21202a21202a21202a625252463e4438323c35303a322c362e2a342c28322c2832524446251f2a181722171720171620171620171620171620f9ddbbf9cca9f6b696f1a786eda384d389709b6d63685352f5d6b5f2c0a2ecaa8ae09074d4876eba7060946c64625150eacdb1e3b698da9a7cc57a60b76d599e5b528e6b61423339503e40503e40503e40503e40503e40503e40503e40503e405c4c4c5c4c4c5c4c4c5c4c4c5c4c4c5c4c4c5c4c4c5c4c4c514744514744514744514744514744514744514744514744f9dcbaf8cba9f5b493f2aa8beaa182d48b718f645d594547f6d6b5f2c0a0eba686de9678cf846caf6a5a7955515d494aeacdb0e3b597d6967bc57e66b0675393564b6f4f4d493a3c"},{"name":"Hong Kong 1962","zh":"香港，一九六二","colors":["f7dfc2","b23532","265952","120a0a"],"frames":144,"edge":"0000000000010101010109090908082a251c110b4a4335261f676053443d867f71635ca39b8f817bbeb5aa9d98d4cbc1b5b0e3dad1c7c3eee8e2dcd9f5f1efecebf5f5f5f4f4f7f7f7f7f7fbfbfbfbfbfdfdfdfdfdfefefefefefefefefefe","study":"83584e55473f1b352f182d291423201017150c0f0e0b0b0b9e746476584e35403719322d152824111a180c0f0e0b0d0dbf8f7a9a6b5f58443c18342d152a25121a180d0d0d0b0d0de9c9ade0bba2deb199dfa892d39680c58470cd8774e39c86e4bba2e2b69ce2af97e3a892dc9a84d18b78cb826ed08c78deb097dbac95d9a78fdba38eda9e87d49884cd917ec9937e1a393419352e152c2613201d0e15140c0f0e0b0d0d0c0c0c364a4120423a183732142d28121d1a0e11100c0f0e0b0d0d6d5d5149574d1d342f162b26121e1b0f110f0b0d0d0b0d0df1d2b7edbfa5e5a78fd18a76c96d5ec365569d4b40b49280ebc4aae4b299dd9d86d28673c87060c46052af5446946857e0b9a0daa891d39581c9816fc27060ba5e4fb25b4d9f6e5e685448111f1e111b181017150e15140d13110e11100d100f6a5246283a3420312c162422101c1a1018180e15140d1312464f45464d453c413b2128221012120f11100d100f0c0f0ef1d3b8ecb89de39c86d67564ce7464a35448af6e615d463eecc8aee4ae96db907dcc695abc564aa1463c9a605262483fe2c0a6d8a38dce8976be6555ab4339943730884c437450464238320e15160d14130d14130d14130d14130d14130d141352463c30332e2a302c262d28222a261c252218221e17201e392f261e1e1c1f1e1c1c1d1a171a171416160e110f0d100ff1d4b8eab49ce0917dd37362c770609d4e427f504742352fecc9aee2a890d48672be584cad5448923e36734a404e423ae3c2a8d59d88c77b6aad473e973d347d2d276d453c3b2c275d4e455d4e455d4e455d4e455d4e455d4e455d4e455d4e45423a33423a33423a33423a33423a33423a33423a33423a33282421282421282421282421282421282421282421282421f1d3b8e9b399dd8b79d17767c57263a85145663f385f4d44eccaaee2a68ecf7a68bc5f51a54e438a3a335a3e35433a32e3c2a8d49b86be6b5ca74d428f342c722b265a3d36221e1b"},{"name":"Arrakis Gold","zh":"厄拉科斯之金","colors":["faf0dc","e2af6f","9e5b34","1a130f"],"frames":180,"edge":"000000000001010101010909090909201d1e1f1c3c393a3a355c595857517e7a77746d9d9a958f89bbb7b0a8a1d4d0c7bdb5e8e3d8ccc5f5f0e6dbd5f9f6f0e9e6f5f6f4f3f2f7f7f7f7f7fbfbfbfbfbfdfdfdfdfdfefefefefefefefefefe","study":"cba377b0733b945c317f593d4f2e192f1e101b150e19130bcda274b678409c683f6b40224e2d16321f121c140c1a140ccca16fb77f4b8a573061371a4d2c16301f111c150e1a110cf5e7cbf4e4c6f4e0c0f5dfbdf2dcb6ead3aee4caa5d2ae85eedcbceedabaeed8b2ecd6b0e3caa2e0c69ed6bc94d2aa80e7d1b2e4ceaeead4b2ddc8a1e2c69ed3b790c8a985d7b68f8956307e4e2e714b314f33213120131c150e1b150e19130ba0704c824f2d6e41225630193620121f160e1c140d1a140c8657366b3e205b32184b2a16311f1120160f1a140d1a110cf8ead2f6e3c3f6dcb4f1d0a3edc58deec183d0a56cc4a57ff3e4c6f2dcb8ecd1a8e6c494e3b880e1b274c09766c3a988e9dabce7d1adddc39cdab889d8b07ad3a670ad8453aa8f6cc2ae92533c2b534132352519302117291c1421190f1f170fbca48b60422c5032203d25143420142e1c1026181022160f988267533b28412b1c2c1b0f21160e20150f1d150e1a140cf7ead2f7e1bdf3d7a9f0c68bebba7de4af72caa06fae9478f4e6caf0dbb4eed0a2e7bc7fe1b074d49f61be966ca88d71eaddc0e6d0ade2c497d9b17acda46dd1a978b99165a1826376655447382c43342842342743342944362b44362b44362b70604d483628423023402e223c2a1e39281a3624163422168a765f564c43574e454e443b463b323931272e261c2b2219f6ead2f4dfb8f2d0a1eec288e8b980d39f63a989656b5846f4e7ccf1d9b3ecc898e4b272daa86ac89358ac8a6578624ceadec4e4cea8ddbf92cfa266c39860cfaa7c97724a78614a675643675643675643675643675643675643675643675643675543675543675543675543675543675543675543675543746859746859746859746859746859746859746859746859f6ead2f4dfbaf2d09fecc48be8b97fd2a36996734c6f5b46f4e7ccf0d8b2ebc592e0b076d6a467b285528a6a486e5b49eaddc3e2cca6d9b582c79e67c0925ca1794d795e42786958"},{"name":"Ocean Solitude","zh":"海上独处","colors":["eaf3f5","78b0be","244a73","07111f"],"frames":108,"edge":"0000000000010101010108080809081b1613100c372f2c2925574f4d4b487870706f6c989191918eb4aeafb0adcdc7c8cac7ddd8dadcd9ece9eaebeaf5f4f5f6f5f6f6f5f5f6f7f7f7f7f7fafafafafafcfcfcfcfcfefefefefefefefefefe","study":"85a4b14b728630526a29435a2b3f52303d48161e280d151e94b2bc577e91365a74304a62304356202c3a1119220e151e8dafb76287983c62763950662236481723331018220a131cd6e4e5cedfe0cde0e2cbdfe1c3dadbbbd5d7b2cdd0b1cccdcee0e2cce0e1c8dee0c4dce0c2dcdeb8d4d6b2cdd1adc7ccc5d9dbc4d8dbc1d7dbbdd6d9b2ced2a9c4c79ababf9bb8bf425e781f4362183857203951324352101b2807111e05101b42607c294c6e284868213c5812263c09152406101e06111c30516c294865213d58122841081b2e07122106111c06101cdfedeed3e7ebc5e0e5b4d8df9ac8d284bac691c2cc78a0afd5e8eac8e0e6b8d8dea6ced692c2ce7eb4c37aaebd5e8a9cc9dde1bcd4dbaccbd298bfcb87b5c375aab96193a33660767a93a1415467283b4e1222350b192a08172507121f06111c587789243c521a2e440c21360a1c2f0a1a2c0a1726081424405c710a1d3209192a08162607132206121f07111f07111de2edeecde5e9bbdbe29cccd68dc1ce76abbc7cabbb7693a1d8e9eac4dee4add2da8cbeca74acbc609aae72a0b34c7086cee0e1b7d3d8a1c5cc7cadb85d97a74f869a789bab2b4b6262737d44505c39455233404d2e3a4829354225323f25323f364b5a2836441828361828361826341424331322311322313748562d3a4607111f07111f07111e07111f07111f07111fe2eeeec9e2e8aed6dd94c5d18dbdcb71a6b75f82935e727ed8eaebbfdce0a1cad47db2c06da3b55c92a650788a304658cfe1e2b2cfd595bbc86b9eae578c9d58869a4c6e7f1f334550616b50616b50616b50616b50616b50616b50616b50616b30445030445030445030445030445030445030445030445020313d20313d20313d20313d20313d20313d20313d20313ddfeeefc8e2e8abd3dc95c5d288b9c77aa8b94c6f80536673d8eaebbedce09bc8d27eb2c0689fb26596a84266772f4554d0e1e2b2cfd48db7c16b9caa558a9a5a88993d5d6d142737"},{"name":"Silver Gelatin","zh":"明胶银盐","colors":["f4f3ee","bab8b1","545558","0d0e10"],"frames":180,"edge":"0000000000010101010109090909082926211b1349443c31286863584c458782766860a59f92837cc0b9ab9c95d7cfc1b2ace7dfd2c3bdf1eae1d6d2f6f2ede8e5f6f5f4f3f2f7f7f7f7f7fbfbfbfbfbfdfdfdfdfdfefefefefefefefefefe","study":"8586835f62614c4e4e3b3d3d2326251619180d100f0b0d0da1a29e6c6e6c4c4d4d404242373938191c1b0e11100c0e0fb5b5b081827f515352353737393b3b2022210f11100c0e10e9e9e2e6e6dfe2e3dce0e1daddded7d0d1cac2c3bcbcbcb5e0e0dadcdcd5dbdcd5d8d8d0d4d4cdc7c8c1bec0b8c0c0bbd6d7d0d2d2cbd5d6cfcfcfc8c7c8c1bfc0b9babbb4babbb6585a5a3c3e3e2b2d2c1d1f1f1315150d100f0c0e100b0d0d5c5c5c4b4e4c3c3f3e3638381e21201113120e10100c0e0f7275735658583436353537372b2d2c1417160d100f0c0e10eeeee7e7e7e0dfe0d9d5d6cfc5c5bec6c6bcaeaea8969792e6e7e0dfe0d9d3d4ccccccc5c2c2bbb8b8b09f9f98838581dbdbd5d4d4cdc5c5bebfc0b9bcbcb5a9a9a298989392938d7376731a1c1c1719181315151113140f11130e11110c0f0e7a7d7b3d403f2a2c2c2022221a1c1c16181a1214160f12127073715d5f61585a5a303332181a1a1113150f11130d0f11efefe8e4e5dedbdcd5cfcdc5c6c5bdb8b8b1adaea9656767e8e8e2deded7d3d3ccc3c4bcacaca5a2a39c9d9e996d6f6eddded7d2d2cbc5c5beb6b6af93938c7f807b8f8f8b7676744446451a1a1b1214161214161214151214151113151113155456552a2c2c282a2a2528292226261e22221b1e1e191c1c656766404242464948414343393b3a2d2f2f2123231c1e1eefefe8e3e4ddd7d8d1cdccc3c9c9c2abaca58586823e4040e8e9e2dcdcd5cecec7b8b8b0aaaaa2969791787a774a4c4cddded7cecfc8bebfb8a1a29b8f90897f7f7b747673565958424444424444424444424444424444424444424444424444494b4a494b4a494b4a494b4a494b4a494b4a494b4a494b4a323434323434323434323434323434323434323434323434eeeee7e3e4ddd7d7d0cfcdc5c5c6bfaaaaa3717270484a4ae8eae2dbdcd4c9cac2b5b6adaaaca4969692636664454847dedfd8cccdc6b5b6af9899928b8b868485805a5c5c242626"},{"name":"Roman Afternoon","zh":"罗马午后","colors":["faf1e1","d97b54","5e6b47","1c1612"],"frames":144,"edge":"0000000000010101010108080808081b181a1c193733353734575355575279757677729996969590b7b4b2b1aad1cecbc7c1e4e1ddd7d1f2efebe5e0f9f7f4f0edf1f6f5f5f4f7f7f7f7f7fbfbfbfbfbfdfdfdfdfdfefefefefefefefefefe","study":"c8a8879b74497264413e432830351f232317181610171511bd9a7a98734872664340452a30351f232416181610171510ba9171966c447d6e4d3e432930351f242216181610171511efe4ceebd8c5efd9c4e9d0b8e9cbb3e9cbb3e3c5acd1b194edd8c0ecd3bcedd0b6f0cab0ecc2a6e4b79adcad91d0a98ce7ceb5e7cab1e9c5abe5baa0d8ad91cca183c59e80d2ae92686b4e41482b393d262d2f1f22231619171117150f1715116268474850303d44293236202627191a19121817101715105857373f442a383a232e2f1e232217191711161710171511f7ebd9f6dfcbf5d0b7eebea0e3a785d89570d5a285bca28af2e0cdf1d4baf0c4a8eab493e3a07ce5986fce94709a8b6ee8d3bde6c4aae1b598dda383db966fd28a61a26d48a893788b72582b2c1c27281a1f21151d1e151a1b1316171015160f8e7c623a3e2a2e321f282a1a2226182022161c1d141a1a1381745b2829192223171e1f151c1b141a1a1317181115160ff7ecd9f6dac3f3c8abf1ad89eda985cf8e69bb8c6e8d745af3e4cff1cfb6eebd9eeba07be4986fce8a60c49a76867257e9d7c3e4c2a7e1ad90d98c67cf7c53ba7a52a67e5c6d5f4352463724241b1d1e151c1d141c1d141c1d131c1d131c1d13635a4a3e403236382a3233272e30242a2c2027281c27281c5a4f3f29282026241d22211a1e1e18191a14161811161811f7ecd9f5d6bcf3bfa0f1ad8beba883c1825e95755c524536f2e4d1f2ceb4eeb696ea9e76e09870be7c539676575f5544e7d9c5e6bfa6e0a686d5835ac67952a769409274574c422f4a3e314a3e314a3e314a3e314a3e314a3e314a3e314a3e314a42334a42334a42334a42334a42334a42334a42334a4233706a5d706a5d706a5d706a5d706a5d706a5d706a5d706a5df7ecd9f4d6bcf2be9ef0b391e9a882d48e6989674c504233f2e4d0f2cdb2eeb18fe8a47fda946ac07c5380634a4f4434e8d9c6e4bda4dc9e7cd18a63be724a9f633d765f46675f51"},{"name":"Seoul Afterglow","zh":"首尔余晖","colors":["f2edf6","d47b9e","3a589c","0c1020"],"frames":108,"edge":"000000000001010101010908080807221d150d0d433b2f211c625a4f423d837a706560a29a908682bdb5ada4a0d4ccc5bebae4dcd6d0cdefeae7e5e2f7f4f3f2f1ecf5f5f6f5f6f7f7f7f7fafafafafafcfcfcfcfcfefefefefefefefefefe","study":"a081a679638f3d44722e3a60272f4f1820331319250e121fb599b68c729c5852822f3c682632521a22381319250e1420c9aabfae8cac725b862c3a642630551a233a121623101622e7dce6e1d4dfe5cfdbe5ced8d9bbc9d0adbcd3b2c0e2becce4d2dee6d1dee4cad9e6c8d6e2c0cedbb5c4d4aabad6aec0ddc7d5dcc7d4dcc3d0dcc0d0ddbeced9b8c9d5b5c6d0b3c39198b62035681b2e5a1423440f19320a122309111f0a0f1c72779e344a7f20366c1a2e5b12203e0c14280a122009101e706992485683213362182953111f3f0b15270b101f09101cefe6eeedd8e5e0c1d3deb4cad39cb8cc90afc190a9b8a2b9ebdbe6e7cedce3bdd0deaec6d69bbad08badc98baa967090e0cedbdbc1d0d8b2c6d1a4bcc994b3c582a5c183a5a0799994899c12203f111d380e19300e182e0e162b0a13260a1222706684304063273556192745111d38101b350e182e0d152a6e6183273452202b46121a2f0b15270b13260b132409111feee7eeecd5e3ebc2d7e5a6c2dfadc6c188acbf9cb97d728becdee9e7c9dbe3b6ccdc99b6d28cafba78a2a47da6726386e1d4dfdbbfced3a8bdc98aa9bb7396a16088906b9667587c5450631821370f162b0c162a0c162a0c162a0e152a0e152a4e4b64313c502c344a2b3248283046232c4220283e20283e2a2b461319280911220a12220a12220a12220a12220a1222eee7efebd1e0e9b9cfe3a5c1dea3c2b77d9f957e97514b5fecdee8e6c6d6e0adc4d490b0c888aba86d957c6287504b64e1d5dfd8b9cbce9eb5b97697a9688b8a557e6d5a7c2a28446e6a796e6a796e6a796e6a796e6a796e6a796e6a796e6a794442584442584442584442584442584442584442584442582d30432d30432d30432d30432d30432d30432d30432d3043eee7efebd1e0e7b6cde4a8c5dba3c0c48aaa7f6b846e6b79eadee8e6c4d5dea6bfd291b2c284a8a46b91685675444158e0d4ded6b7c9ca93acb67898a16285814f785e506e24243b"}];
  const clamp=(n,l=0,h=1)=>Math.min(h,Math.max(l,n));
  const bytes=hex=>Uint8Array.from(hex.match(/../g)||[],s=>parseInt(s,16));
  const names=data.map(d=>d.name), n=data.length;
  data.forEach(d=>{d.samples=bytes(d.edge);d.rgb=bytes(d.study);d.sec=d.frames/60;});
  const V='attribute vec2 point; varying vec2 uv; void main(){uv=vec2(point.x*.5+.5,.5-point.y*.5);gl_Position=vec4(point,0.,1.);}';
  const F=`precision highp float;
varying vec2 uv;
uniform sampler2D lut;
uniform vec3 cur,prev;
uniform float ec[5],ep[5],fade,pixel;
vec3 coat(float id,float layer,vec2 pos,float pass){
  vec2 s=vec2((clamp((pos.x-.016)/.968,0.,1.)*7.+.5)/8.,
              (id*30.+pass*6.+layer*3.+clamp((pos.y-.12)/.76,0.,1.)*2.+.5)/300.);
  return texture2D(lut,s).rgb;
}
float curve(float e[5],float y){
 float u=clamp(y,0.,.99999)*4.;float f=fract(u);float a,b,c,d;
 if(u<1.){a=2.*e[0]-e[1];b=e[0];c=e[1];d=e[2];}
 else if(u<2.){a=e[0];b=e[1];c=e[2];d=e[3];}
 else if(u<3.){a=e[1];b=e[2];c=e[3];d=e[4];}
 else{a=e[2];b=e[3];c=e[4];d=2.*c-b;}
 return .5*((2.*b)+(-a+c)*f+(2.*a-5.*b+4.*c-d)*f*f+(-a+3.*b-3.*c+d)*f*f*f);
}
vec3 plate(vec3 scene,float e[5]){
 float id=scene.x, t=scene.y, p=scene.z;
 float edge=curve(e,uv.y);float dist=edge-uv.x;
 float v=uv.y-.5, amp=.016+.014*sin(2.02*id+.9);
 float breeze=sin(2.8*uv.y+.7*p+.72*t+id)*amp;
 float glass=clamp(dist,0.,1.);
 // Five colour-control lattices sampled at distinct points of the handoff.
 // Parameterise each side in moving-edge coordinates, rather than stretching
 // the entire colour field as the light reaches the end of the strip.
 float pass=t<.35?(t-.23)/.12:t<.47?1.+(t-.35)/.12:t<.62?2.+(t-.47)/.15:3.+(t-.62)/.25;
 pass=clamp(pass,0.,4.);float l=floor(pass),r=min(4.,l+1.);float f=fract(pass);
 vec2 a=vec2(uv.x/max(edge,.008),uv.y),b=vec2((uv.x-edge)/max(1.-edge,.008),uv.y);
 vec3 paper=mix(coat(id,1.,a,l),coat(id,1.,a,r),f);
 vec3 dark=mix(coat(id,0.,b,l),coat(id,0.,b,r),f);
 // Thin rim separating the transparent colour wash from the unexposed field.
 float feather=max(.0009,pixel);
 float mask=smoothstep(-feather,feather,dist);
 float halo=exp(-abs(dist)*53.);
 paper=mix(paper,vec3(1.,.98,.94),halo*.11);
 dark=mix(dark,paper, .30*exp(-max(0.,-dist)*33.));
 // Unequal spacing and moving sabre-shaped edges like a nested film gate.
 float rib=0.;
 for(int j=1;j<=7;++j){
   float k=float(j);
   float spread=(.007*k+.0048*k*k)*(.57+.43*min(1.,p*1.27));
   float warp=(breeze+.0045*sin((3.8+k*.17)*v+k*.63+t*.62))*(k*.30);
   float d=dist-spread-warp;
   float shine=exp(-abs(d)*360.);
   float shade=exp(-max(d,0.)*43.)*smoothstep(-.002,.002,d);
   rib+=(.029*shine-.050*shade)*(1.-k*.072);
 }
 paper=clamp(paper+rib,.0,1.);
 vec3 result=mix(dark,paper,mask);
 float rim=exp(-abs(dist)*390.)*.23;
 result=mix(result,vec3(1.,.98,.93),rim);
 return result;
}
void main(){
 vec3 c=plate(cur,ec);
 if(fade<.999){c=mix(plate(prev,ep),c,fade);}
 // Subpixel print grain; generated in the shader, not a magnified noisy bitmap.
 vec2 cell=floor(gl_FragCoord.xy);
 float grain=fract(52.9829189*fract(dot(mod(cell,4000.),vec2(.06711056,.00583715))))-.5;
 gl_FragColor=vec4(clamp(c+grain*.008,0.,1.),1.);
}`;
  function edge(d,t){
    const s=clamp(t/d.sec)*18,k=Math.min(17,Math.floor(s)),f=s-k;
    const a=new Float32Array(5);
    for(let j=0;j<5;j++) a[j]=(d.samples[k*5+j]*(1-f)+d.samples[(k+1)*5+j]*f)/255;
    return a;
  }
  function gpu(canvas){
    let gl;
    try{gl=canvas.getContext('webgl',{antialias:false,alpha:false,depth:false,stencil:false,premultipliedAlpha:false,preserveDrawingBuffer:false,powerPreference:'low-power'});}catch{}
    if(!gl) return null;
    // Pure CPU implementations of WebGL are slower here than the browser's
    // full-resolution vector painter. Driver identity is transient and local.
    // Neither user agent nor network conditions participate in this decision.
    try {
      const info=gl.getExtension('WEBGL_debug_renderer_info');
      if(info&&/SwiftShader|llvmpipe|Software Rasterizer/i.test(String(gl.getParameter(info.UNMASKED_RENDERER_WEBGL)))){
        canvas.dataset.filmCpu='true';
        const disposer=gl.getExtension('WEBGL_lose_context');
        if(disposer)disposer.loseContext();
        canvas.remove();
        return null;
      }
    }catch{}
    function shader(type,src){const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));return s;}
    try {
      const pg=gl.createProgram();const vert=shader(gl.VERTEX_SHADER,V), frag=shader(gl.FRAGMENT_SHADER,F);gl.attachShader(pg,vert);gl.attachShader(pg,frag);gl.linkProgram(pg);if(!gl.getProgramParameter(pg,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(pg));gl.deleteShader(vert);gl.deleteShader(frag);gl.useProgram(pg);
      const quad=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,quad);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pg,'point');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
      const tx=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tx);
      const atlas=new Uint8Array(8*300*4);let k=0;data.forEach(s=>{const arr=bytes(s.study);for(let i=0;i<arr.length;i+=3){atlas[k++]=arr[i];atlas[k++]=arr[i+1];atlas[k++]=arr[i+2];atlas[k++]=255;}});
      gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,8,300,0,gl.RGBA,gl.UNSIGNED_BYTE,atlas);
      gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
      const u=Object.fromEntries(['cur','prev','ec[0]','ep[0]','fade','pixel'].map(x=>[x,gl.getUniformLocation(pg,x)]));gl.uniform1i(gl.getUniformLocation(pg,'lut'),0);
      const max=gl.getParameter(gl.MAX_VIEWPORT_DIMS);
      return (i,t,j,q,transition,width,height)=>{
        const w=Math.min(max[0],Math.max(1,width)),h=Math.min(max[1],Math.max(1,height));
        if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;gl.viewport(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight);}
        const e=edge(data[i],t),old=edge(data[j],q);gl.uniform3f(u.cur,i,clamp(t/data[i].sec),e[2]);gl.uniform3f(u.prev,j,clamp(q/data[j].sec),old[2]);gl.uniform1fv(u['ec[0]'],e);gl.uniform1fv(u['ep[0]'],old);gl.uniform1f(u.fade,transition);gl.uniform1f(u.pixel,1.2/gl.drawingBufferWidth);gl.drawArrays(gl.TRIANGLES,0,3);return true;
      };
    }catch{ return null; }
  }
  let serial=0;
  function vector(el){
    const S='http://www.w3.org/2000/svg';
    const create=(p,n,attrs={})=>{const e=document.createElementNS(S,n);for(const [a,v] of Object.entries(attrs))e.setAttribute(a,v);p.append(e);return e;};
    const svg=create(el,'svg',{viewBox:'0 0 1000 300',preserveAspectRatio:'none','aria-hidden':'true',focusable:'false','class':'film-vector'});
    const prefix='film-vector-'+(++serial)+'-';
    function layers(k){
      const g=create(svg,'g'),defs=create(g,'defs');
      const gradients=[0,1].map(l=>{
        const id=prefix+k+'-'+l,gr=create(defs,'linearGradient',{id,gradientUnits:'userSpaceOnUse',y1:0,y2:0,x1:0,x2:1000});
        return {id,gr,stops:Array.from({length:8},(_,i)=>create(gr,'stop',{offset:i/7}))};
      });
      const [dark,light]=gradients;
      create(g,'rect',{x:0,y:0,width:1000,height:300,fill:'url(#'+dark.id+')'});
      const face=create(g,'path',{fill:'url(#'+light.id+')'});
      const ribs=Array.from({length:7},()=>create(g,'path',{stroke:'#20171b','stroke-opacity':'.065','stroke-width':3,fill:'none'}));
      const rim=create(g,'path',{fill:'none',stroke:'#f5eadf','stroke-opacity':'.42','stroke-width':'1.2'});
      return {g,gradients,face,ribs,rim};
    }
    const old=layers(0),live=layers(1);
    function render(group,id,time){
      const d=data[id],pos=clamp(time/d.sec),e=edge(d,time),arr=d.rgb;
      const tab=clamp(pos<.35?(pos-.23)/.12:pos<.47?1+(pos-.35)/.12:pos<.62?2+(pos-.47)/.15:3+(pos-.62)/.25,0,4);
      const lo=Math.floor(tab),hi=Math.min(4,lo+1),pct=tab-lo;
      const query=(p,l,r,x,c)=>arr[(((p*2+l)*3+r)*8+x)*3+c];
      const coords=(l,k)=>{const vals=[0,1,2].map(c=>Math.round((1-pct)*query(lo,l,1,k,c)+pct*query(hi,l,1,k,c)));return 'rgb('+vals.join(',')+')';};
      for(let l=0;l<2;l++){
        const {gr,stops}=group.gradients[l];gr.setAttribute('x1',l?0:Math.round(e[2]*1000));gr.setAttribute('x2',l?Math.max(1,Math.round(e[2]*1000)):1000);
        stops.forEach((s,x)=>s.setAttribute('stop-color',coords(l,x)));
      }
      function path(k){
        const sp=(.007*k+.0048*k*k)*(.57+.43*Math.min(1,e[2]*1.27))*1000;
        const x=Array.from(e,(v,j)=>Math.round(v*1000-sp-k*2.1*Math.sin(j*.84+id+pos)) );
        let d='M'+x[0]+' 0';
        for(let j=0;j<4;j++){
          let a=(x[j+1]-(j?x[j-1]:2*x[j]-x[j+1]))/6;
          let b=((j===3?2*x[4]-x[3]:x[j+2])-x[j])/6;
          d+='C'+Math.round(x[j]+a)+' '+(75*j+25)+' '+Math.round(x[j+1]-b)+' '+(75*j+50)+' '+x[j+1]+' '+75*(j+1);
        } return d;
      }
      const boundary=path(0);group.face.setAttribute('d',boundary+'H0V0Z');group.rim.setAttribute('d',boundary);
      group.ribs.forEach((el,k)=>el.setAttribute('d',path(k+1)));
    }
    return (i,t,j,q,fade)=>{if(fade<.998){old.g.removeAttribute('display');render(old,j,q);}else old.g.setAttribute('display','none');render(live,i,t);live.g.setAttribute('opacity',Math.round(fade*1000)/1000);};
  }
  const key='young.film.preference.v1';
  function read(){try{return JSON.parse(localStorage.getItem(key)||'null')||{};}catch{return {};}}
  function write(v){try{localStorage.setItem(key,JSON.stringify(v));}catch{}}
  function setup(){
    const stages=Array.from(document.querySelectorAll('[data-film-stage]'));if(!stages.length)return;
    const slots=Array.from(document.querySelectorAll('[data-film-controls]'));
    const motion=matchMedia('(prefers-reduced-motion: reduce)'),pref=read();
    let index=Number.isInteger(pref.index)&&pref.index>=0&&pref.index<n?pref.index:0;
    let auto=pref.auto!==false,paused=motion.matches||pref.paused===true;
    let t=data[index].sec*.39,j=index,q=t,trans=1,last=0,raf=0;
    const state=[],controls=[];
    const en=()=>/^en\b/i.test(document.documentElement.lang||'');
    const txt=(zh,english)=>en()?english:zh;
    const num=i=>String(i+1).padStart(2,'0');
    const name=i=>en()?data[i].name:data[i].zh;
    const btn=(type,cls)=>{const e=document.createElement(type);e.className=cls;return e;};
    function persist(){write({index,auto,paused});}
    function refresh(){
      state.forEach(s=>{s.el.dataset.filmIndex=String(index);s.el.dataset.filmMotion=paused?'off':'on';});
      controls.forEach(s=>{
        s.group.setAttribute('aria-label',txt('选择胶片背景','Choose a film background'));
        s.idx.textContent=num(index)+' / 10';s.title.textContent=name(index);
        s.auto.textContent=txt('连映','Sequence');s.auto.setAttribute('aria-label',txt('十组循环连映','Cycle through all ten films'));s.auto.setAttribute('aria-pressed',String(auto));
        s.play.textContent=paused?txt('播放','Play'):txt('暂停','Pause');s.play.setAttribute('aria-label',paused?txt('播放背景动画','Play background motion'):txt('暂停背景动画','Pause background motion'));
        s.chips.forEach((b,k)=>{const label=num(k)+' · '+name(k);b.title=label;b.setAttribute('aria-label',label);b.setAttribute('aria-pressed',String(k===index));});
      });
      window.dispatchEvent(new CustomEvent('filmchange',{detail:{index,name:data[index].name,paused,auto}}));
    }
    // A selected film stays on screen and breathes on a reversible curve.
    // No hard reset from exposed paper to black when a single study repeats.
    function localTime(){const d=data[index].sec;if(auto)return Math.min(t,d);const p=t%(2*d);return p<=d?p:2*d-p;}
    function draw(){for(const s of state){if(!s.visible||!s.draw)continue;const d=window.devicePixelRatio||1;s.draw(index,localTime(),j,q,trans,Math.round(s.w*d),Math.round(s.h*d));}}
    function request(){if(raf||document.hidden||!state.some(s=>s.visible))return;raf=requestAnimationFrame(frame);}
    function frame(now){raf=0;const dt=last?Math.min(.08,(now-last)*.001):0;last=now;
      if(!paused){t+=dt;trans=Math.min(1,trans+dt/.23);
      if(auto&&t>=data[index].sec){j=index;q=t;index=(index+1)%n;t=0;trans=0;refresh();}}
      draw();
      if(!paused)request();else last=0;
    }
    function choose(i){if(!Number.isInteger(i)||i<0||i>=n)return false;j=index;q=localTime();index=i;auto=false;t=paused?data[index].sec*.46:0;trans=paused?1:0;last=0;persist();refresh();request();return true;}
    function setPaused(x){paused=!!x;last=0;persist();refresh();request();}
    for(const el of stages){
      el.setAttribute('aria-hidden','true');const c=document.createElement('canvas');c.setAttribute('aria-hidden','true');el.append(c);
      const r=el.getBoundingClientRect(), s={el,draw:null,visible:true,w:r.width,h:r.height};state.push(s);let svg=null;
      function renderer(draw){if(draw){s.draw=draw;el.dataset.filmRenderer='webgl';}else{s.draw=svg||(svg=vector(el));el.dataset.filmRenderer='vector';}}
      renderer(gpu(c));c.addEventListener('webglcontextlost',e=>{if(c.dataset.filmCpu)return;e.preventDefault();renderer(null);request();});c.addEventListener('webglcontextrestored',()=>{if(c.dataset.filmCpu)return;renderer(gpu(c));request();});
      if('ResizeObserver'in window)new ResizeObserver(([entry])=>{s.w=entry.contentRect.width;s.h=entry.contentRect.height;request();}).observe(el);
      else addEventListener('resize',()=>{let r=el.getBoundingClientRect();s.w=r.width;s.h=r.height;request();},{passive:true});
      if('IntersectionObserver'in window)new IntersectionObserver(([e])=>{s.visible=e.isIntersecting;if(!s.visible){if(!state.some(o=>o.visible)){cancelAnimationFrame(raf);raf=0;last=0;}}else{last=0;request();}}).observe(el);
    }
    for(const host of slots){
      const cap=btn('div','film-desk__caption'),idx=btn('span','film-desk__index'),title=btn('span','film-desk__title'),tr=btn('div','film-desk__transport');
      const play=btn('button','film-desk__play'),cycle=btn('button','film-desk__auto'),g=btn('div','film-desk__swatches');play.type=cycle.type='button';g.setAttribute('role','group');tr.append(play,cycle);cap.append(idx,title,tr);host.replaceChildren(cap); // Keep the transport, but omit the colour-swatch row.
      const chips=data.map((s,k)=>{const b=btn('button','film-chip');b.type='button';b.dataset.index=String(k);b.setAttribute('dir','ltr');const sample=btn('span','film-chip__sample');sample.setAttribute('aria-hidden','true');const seq=btn('span','film-chip__number');seq.textContent=num(k);b.append(sample,seq);g.append(b);b.onclick=()=>choose(k);
        b.onkeydown=e=>{const cmd={'ArrowRight':(k+1)%n,'ArrowLeft':(k+n-1)%n,Home:0,End:n-1}[e.key];if(cmd===undefined)return;e.preventDefault();choose(cmd);chips[cmd].focus();};return b;});
      play.onclick=()=>setPaused(!paused);
      cycle.onclick=()=>{t=localTime();auto=!auto;if(auto){paused=false;t=Math.min(t,data[index].sec*.7);}last=0;persist();refresh();request();};
      controls.push({idx,title,auto:cycle,play,group:g,chips});
    }
    new MutationObserver(refresh).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
    function reduced(){if(motion.matches){paused=true;last=0;refresh();request();}}
    if(motion.addEventListener)motion.addEventListener('change',reduced);else motion.addListener(reduced);
    document.addEventListener('visibilitychange',()=>{last=0;if(document.hidden){cancelAnimationFrame(raf);raf=0;}else request();});
    window.FilmBackground=Object.freeze({select:choose,next:()=>choose((index+1)%n),pause:()=>setPaused(true),play:()=>setPaused(false),state:()=>({index,auto,paused,name:data[index].name}),names:Object.freeze(names.slice())});
    refresh();request();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',setup,{once:true});else setup();
})();
