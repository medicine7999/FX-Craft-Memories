# -*- coding: utf-8 -*-
"""
重建 lighting.hip 的 Solaris 布光模板（原文件用 Houdini 20.5.654 保存）。

用法（后台 hython，不开界面）：
    hython rebuild_lighting.py  lighting_rebuild_v001.hip

说明
- 节点类型、位置、连线、显示/渲染标记、表达式全部按 hip 原样写入。
- parms：和该节点类型默认值比对过、确认改动过的参数。
- stored：这类节点（内置编译节点、MaterialX 节点等）在云端拿不到默认值表，
  所以把 hip 里存的全部值照原样写回；其中多数就是默认值，写回不会改变结果。
- 这个脚本是从 hip 文本直接解析生成的，没有在真实 Houdini 里跑过。
  每一步失败都会打印出来，不会中断，跑完看一眼末尾的失败清单。
"""
import sys, json, zlib, base64
import hou

NODES = [
    dict(path="/stage/scene", type="sopcreate",
         pos=(-3.271, -2.095),
         flags=["render"],
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "layerbreak1", 0]],
         parms=[
             ("enable_pathprefix", ["off"]),
             ("pathprefix", [""]),
             ("enable_setmissingwidths", ["off"]),
         ],
         stored=[
             ("primitivedefinitiongroup", ["0"]),
             ("geometryhandlinggroup", ["0"]),
             ("importdatagroup", ["1"]),
             ("materialsgroup", ["0"]),
             ("materials", ["0"]),
         ],
    ),
    dict(path="/stage/materiallibrary1", type="materiallibrary",
         pos=(-4.4, -5.332),
         color=(0.55, 0.7, 0.75),
         inputs=[[0, "graftbranches2", 0]],
         stored=[
             ("genpreviewshaders", ["on"]),
             ("allowparmanim", ["off"]),
             ("referencerendervars", ["on"]),
             ("parentprimtype", ["UsdGeomScope"]),
             ("matpathprefix", ["/shot/geometry/materials/"]),
             ("matnet", ["."]),
             ("containerpath", ["/materials/"]),
             ("fillmaterials", ["0"]),
             ("materials", ["3"]),
             ("enable1", ["on"]),
             ("matflag1", ["on"]),
             ("matnode1", ["FLOOR"]),
             ("matpath1", ["FLOOR"]),
             ("assign1", ["on"]),
             ("geopath1", ["/shot/geometry/Geometry/floor"]),
             ("enable2", ["on"]),
             ("matflag2", ["off"]),
             ("matnode2", ["BASIC"]),
             ("matpath2", ["BASIC"]),
             ("assign2", ["on"]),
             ("geopath2", ["/shot/geometry/Geometry/box"]),
             ("enable3", ["on"]),
             ("matflag3", ["off"]),
             ("matnode3", ["GLASS"]),
             ("matpath3", ["GLASS"]),
             ("assign3", ["on"]),
             ("geopath3", ["/shot/geometry/Geometry/spheres"]),
         ],
    ),
    dict(path="/stage/camera1", type="camera",
         pos=(-4.4, -7.591),
         color=(0.3, 0.55, 0.75),
         inputs=[[0, "configurelayer1", 0]],
         parms=[
             ("primpath", ["/shot/cameras/$OS"]),
             ("t", ["-0.012149534182035404", "0.0850722395938251", "-0.7585527137248917"]),
             ("r", ["0.16215449025477896", "-179.1081038021513", "-1.1903642233334288e-5"]),
             ("clippingRange", ["0.0032447688572967213", "3244.7688572967213"]),
             ("aperture", ["setratio"]),
             ("horizontalAperture", ["41.42140196741093"]),
             ("focusDistance", ["0.6324925186752176"]),
             ("fStop", ["3.2"]),
             ("xn__karmacamerause_lensshader_control_subg", ["set"]),
             ("xn__karmacamerause_lensshader_rhbg", ["on"]),
             ("xn__karmacameralensshadervop_control_5sbg", ["set"]),
             ("xn__karmacameralensshadervop_4fbg", ["/stage/LENS/kma_physicallens1"]),
         ],
    ),
    dict(path="/stage/RIM_L", type="light::2.0",
         pos=(5.201, -7.667),
         color=(1.0, 0.75, 0.2),
         parms=[
             ("lighttype", ["UsdLuxRectLight"]),
             ("t", ["1.5215417484926674", "0.9073134770174226", "0.6814482536568897"]),
             ("r", ["-27.7297438887206", "68.35135622155386", "-1.4446800574452045e-5"]),
             ("xn__inputsexposure_vya", ["5.84"]),
             ("xn__inputswidth_zta", ["0.5"]),
             ("xn__inputsheight_mva", ["2"]),
             ("spotlightenable", ["on"]),
             ("xn__inputsshapingconeangle_wcbhe", ["18.4"]),
         ],
    ),
    dict(path="/stage/SPOT_BG", type="light::2.0",
         pos=(5.201, -8.796),
         color=(1.0, 0.75, 0.2),
         inputs=[[0, "RIM_L", 0]],
         parms=[
             ("lighttype", ["UsdLuxDiskLight"]),
             ("t", ["-0.010852267117344144", "0.5064672986770975", "0.0733403123706814"]),
             ("r", ["-21.567583072812344", "-176.51352612820105", "-2.870797253450284e-5"]),
             ("xn__inputsexposure_vya", ["7.88"]),
             ("xn__inputsradius_mva", ["0.1"]),
             ("xn__inputswidth_zta", ["0.1"]),
             ("xn__inputsheight_mva", ["0.1"]),
             ("spotlightenable", ["on"]),
             ("xn__inputsshapingconeangle_wcbhe", ["56.1"]),
             ("xn__inputsshapingconesoftness_shbhe", ["0.372"]),
         ],
    ),
    dict(path="/stage/FILL_FRONT", type="light::2.0",
         pos=(5.201, -9.926),
         color=(1.0, 0.75, 0.2),
         inputs=[[0, "SPOT_BG", 0]],
         parms=[
             ("lighttype", ["UsdLuxRectLight"]),
             ("hit", ["on"]),
             ("hitpos", ["-0.08235394954681396", "0", "-0.10052957385778427"]),
             ("hitnormal", ["-0.10522190634556114", "0.1275057014667413", "0.9862406635900187"]),
             ("t", ["-0.6133919371634348", "0.40433950367950977", "-2.210491689583753"]),
             ("r", ["-4.772004966179357", "-165.93184949317734", "0.3891743981808009"]),
             ("xn__inputsexposure_vya", ["2.64"]),
             ("xn__inputsheight_mva", ["3"]),
         ],
    ),
    dict(path="/stage/BOX_FILL_L", type="light::2.0",
         pos=(5.201, -11.055),
         color=(1.0, 0.75, 0.2),
         inputs=[[0, "FILL_FRONT", 0]],
         parms=[
             ("lighttype", ["UsdLuxRectLight"]),
             ("t", ["1.7047666873648", "0.2761883481172404", "-1.2527643846296093"]),
             ("r", ["-6.324333202760342", "-231.32432368619996", "-1.5606292246431796e-5"]),
             ("xn__inputsexposure_vya", ["6.72"]),
             ("spotlightenable", ["on"]),
             ("xn__inputsshapingconeangle_wcbhe", ["15"]),
             ("xn__inputsshapingconesoftness_shbhe", ["0.179"]),
         ],
    ),
    dict(path="/stage/FILL_ENV", type="light::2.0",
         pos=(5.201, -12.185),
         color=(1.0, 0.75, 0.2),
         inputs=[[0, "BOX_FILL_L", 0]],
         parms=[
             ("lighttype", ["UsdLuxRectLight"]),
             ("t", ["0.3388942433731316", "5.399475598342116", "-0.5043960767152641"]),
             ("r", ["-81.89190438620398", "-180.40540032168863", "-1.1019281686119336e-5"]),
             ("xn__inputsexposure_vya", ["8"]),
             ("spotlightenable", ["on"]),
         ],
    ),
    dict(path="/stage/RIM_R", type="light::2.0",
         pos=(5.201, -13.314),
         color=(1.0, 0.75, 0.2),
         inputs=[[0, "FILL_ENV", 0]],
         parms=[
             ("lighttype", ["UsdLuxRectLight"]),
             ("hitpos", ["-0.5504205226898193", "0.2767329514026642", "0.6346816420555115"]),
             ("hitnormal", ["-0.49284914147910897", "0.19855286561576502", "0.8471578856972726"]),
             ("shadowpivot", ["-0.5504205226898193", "0.2767329514026642", "0.6346816420555115"]),
             ("shadowtarget", ["-0.120875783264637", "0.10368336737155914", "-0.10366237163543701"]),
             ("t", ["-1.5531132819663966", "0.6005313472574547", "1.8396711748178545"]),
             ("r", ["-13.190625451060681", "-29.52802010701619", "3.49060663653946"]),
             ("xn__inputsexposure_vya", ["8.87"]),
             ("xn__inputswidth_zta", ["0.69"]),
             ("xn__inputsheight_mva", ["0.98"]),
         ],
    ),
    dict(path="/stage/lightmixer1", type="lightmixer",
         pos=(5.186, -14.773),
         color=(1.0, 0.75, 0.2),
         inputs=[[0, "RIM_R", 0]],
         parms=[
             ("setting_layout", ["[{\"type\": \"LightItem\", \"path\": \"/lights/BOX_FILL_L\", \"prim_path\": \"/lights/BOX_FILL_L\", \"rgb\": [55, 55, 55], \"controls\": [\"buttons\"], \"contents\": []}, {\"type\": \"LightItem\", \"path\": \"/lights/FILL_ENV\", \"prim_path\": \"/lights/FILL_ENV\", \"rgb\": [55, 55, 55], \"controls\": [\"buttons\"], \"contents\": []}, {\"type\": \"LightItem\", \"path\": \"/lights/FILL_FRONT\", \"prim_path\": \"/lights/FILL_FRONT\", \"rgb\": [55, 55, 55], \"controls\": [\"buttons\"], \"contents\": []}, {\"type\": \"LightItem\", \"path\": \"/lights/RIM_L\", \"prim_path\": \"/lights/RIM_L\", \"rgb\": [55, 55, 55], \"controls\": [\"buttons\"], \"contents\": []}, {\"type\": \"LightItem\", \"path\": \"/lights/RIM_R\", \"prim_path\": \"/lights/RIM_R\", \"rgb\": [55, 55, 55], \"controls\": [\"buttons\"], \"contents\": []}, {\"type\": \"LightItem\", \"path\": \"/lights/SPOT_BG\", \"prim_path\": \"/lights/SPOT_BG\", \"rgb\": [55, 55, 55], \"controls\": [\"buttons\"], \"contents\": []}, {\"type\": \"CollectionItem\", \"path\": \"/collections.collection:FILL_LIGHTS\", \"prim_path\": \"/collections\", \"rgb\": [55, 84, 99], \"controls\": [\"buttons\", \"master\"], \"contents\": [{\"type\": \"LightItem\", \"path\": \"/lights/BOX_FILL_L\", \"prim_path\": \"/lights/BOX_FILL_L\", \"rgb\": [55, 55, 55], \"controls\": [\"buttons\"], \"contents\": []}, {\"type\": \"LightItem\", \"path\": \"/lights/FILL_ENV\", \"prim_path\": \"/lights/FILL_ENV\", \"rgb\": [55, 55, 55], \"controls\": [\"buttons\"], \"contents\": []}, {\"type\": \"LightItem\", \"path\": \"/lights/FILL_FRONT\", \"prim_path\": \"/lights/FILL_FRONT\", \"rgb\": [55, 55, 55], \"controls\": [\"buttons\"], \"contents\": []}], \"collection_name\": \"FILL_LIGHTS\", \"read_only\": false}, {\"type\": \"CollectionItem\", \"path\": \"/collections.collection:RIM\", \"prim_path\": \"/collections\", \"rgb\": [55, 84, 99], \"controls\": [\"buttons\", \"master\"], \"contents\": [], \"collection_name\": \"RIM\", \"read_only\": true}]"]),
             ("xn__collectionscollectionFILL_LIGHTSinputscolor_5vbvm35csa", ["0.2885420024394989", "0.5415859818458557", "1"]),
             ("xn__collectionscollectionFILL_LIGHTSinputsintensity_b1bvq79csa", ["0.293"]),
             ("xn__collectionscollectionFILL_LIGHTSinputsexposure_0zbvp68csa", ["-1.589"]),
             ("xn__collectionscollectionRIMinputscolor_vlbnm56bka", ["1", "0.8026430010795593", "0.7760480046272278"]),
             ("xn__collectionscollectionRIMinputsintensity_0qbnq90cka", ["0.685"]),
             ("xn__collectionscollectionRIMinputsexposure_qpbnp89bka", ["-0.3532"]),
             ("xn__lightsRIM_Rinputsintensity_b9aqg65a", ["1.891"]),
         ],
         stored=[
             ("num_collections", ["2"]),
             ("primpattern", [""]),
             ("physprimpattern", [""]),
             ("bypassprimpattern", [""]),
             ("xformdescription", ["$OS"]),
             ("localxform", ["off"]),
             ("xOrd", ["srt"]),
             ("rOrd", ["xyz"]),
             ("t", ["0", "0", "0"]),
             ("r", ["0", "0", "0"]),
             ("s", ["1", "1", "1"]),
             ("shear", ["0", "0", "0"]),
             ("scale", ["1"]),
             ("p", ["0", "0", "0"]),
             ("pr", ["0", "0", "0"]),
             ("apply", ["0"]),
             ("reset", ["0"]),
             ("removeunusedtransforms", ["0"]),
             ("collection_prim_1", ["/collections"]),
             ("collection_name_1", ["FILL_LIGHTS"]),
             ("collection_includes_1", ["/lights/FILL_FRONT /lights/BOX_FILL_L /lights/FILL_ENV /lights/SPOT_BG"]),
             ("collection_excludes_1", [""]),
             ("collection_prim_2", ["/collections"]),
             ("collection_name_2", ["RIM"]),
             ("collection_includes_2", ["/lights/RIM_L /lights/RIM_R"]),
             ("collection_excludes_2", [""]),
         ],
    ),
    dict(path="/stage/LENS", type="matnet",
         pos=(-1.626, -4.504),
         color=(0.3, 0.5, 0.65),
    ),
    dict(path="/stage/karmarendersettings1", type="karmarenderproperties",
         pos=(-0.823, -10.603),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "switch1", 0]],
         parms=[
             ("camera", ["/shot/cameras/camera1"]),
             ("light_sampling_mode", ["Light Tree"]),
             ("denoiser", ["oidn"]),
             ("tonemapcurve", ["21"]),
             ("oracle_ociodisplay", ["sRGB - Display"]),
             ("oracle_ocioview", ["Un-tone-mapped"]),
         ],
         stored=[
             ("rendering8", ["0"]),
             ("rendering8_1", ["0", "0", "0", "0", "0"]),
             ("tonemapcurve1pos", ["0"]),
             ("tonemapcurve1interp", ["linear"]),
             ("tonemapcurve2pos", ["0.05"]),
             ("tonemapcurve2interp", ["linear"]),
             ("tonemapcurve3pos", ["0.1"]),
             ("tonemapcurve3interp", ["linear"]),
             ("tonemapcurve4pos", ["0.15000000000000002"]),
             ("tonemapcurve4interp", ["linear"]),
             ("tonemapcurve5pos", ["0.2"]),
             ("tonemapcurve5interp", ["linear"]),
             ("tonemapcurve6pos", ["0.25"]),
             ("tonemapcurve6interp", ["linear"]),
             ("tonemapcurve7pos", ["0.30000000000000004"]),
             ("tonemapcurve7interp", ["linear"]),
             ("tonemapcurve8pos", ["0.35000000000000003"]),
             ("tonemapcurve8interp", ["linear"]),
             ("tonemapcurve9pos", ["0.4"]),
             ("tonemapcurve9interp", ["linear"]),
             ("tonemapcurve10pos", ["0.45"]),
             ("tonemapcurve10interp", ["linear"]),
             ("tonemapcurve11pos", ["0.5"]),
             ("tonemapcurve11interp", ["linear"]),
             ("tonemapcurve12pos", ["0.55"]),
             ("tonemapcurve12interp", ["linear"]),
             ("tonemapcurve13pos", ["0.6000000000000001"]),
             ("tonemapcurve13interp", ["linear"]),
             ("tonemapcurve14pos", ["0.65"]),
             ("tonemapcurve14interp", ["linear"]),
             ("tonemapcurve15pos", ["0.7000000000000001"]),
             ("tonemapcurve15interp", ["linear"]),
             ("tonemapcurve16pos", ["0.75"]),
             ("tonemapcurve16interp", ["linear"]),
             ("tonemapcurve17pos", ["0.8"]),
             ("tonemapcurve17interp", ["linear"]),
             ("tonemapcurve18pos", ["0.8500000000000001"]),
             ("tonemapcurve18interp", ["linear"]),
             ("tonemapcurve19pos", ["0.9"]),
             ("tonemapcurve19interp", ["linear"]),
             ("tonemapcurve20pos", ["0.9500000000000001"]),
             ("tonemapcurve20interp", ["linear"]),
             ("tonemapcurve21pos", ["1"]),
             ("tonemapcurve21interp", ["linear"]),
         ],
         exprs=[
             ("resolutiony", "pythonexprf(\"__import__('loputils').computeResolutionParameter(True, True)\")", "hscript"),
             ("tonemapcurve1value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve1pos\"), 0)", "hscript"),
             ("tonemapcurve2value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve2pos\"), 0)", "hscript"),
             ("tonemapcurve3value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve3pos\"), 0)", "hscript"),
             ("tonemapcurve4value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve4pos\"), 0)", "hscript"),
             ("tonemapcurve5value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve5pos\"), 0)", "hscript"),
             ("tonemapcurve6value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve6pos\"), 0)", "hscript"),
             ("tonemapcurve7value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve7pos\"), 0)", "hscript"),
             ("tonemapcurve8value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve8pos\"), 0)", "hscript"),
             ("tonemapcurve9value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve9pos\"), 0)", "hscript"),
             ("tonemapcurve10value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve10pos\"), 0)", "hscript"),
             ("tonemapcurve11value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve11pos\"), 0)", "hscript"),
             ("tonemapcurve12value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve12pos\"), 0)", "hscript"),
             ("tonemapcurve13value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve13pos\"), 0)", "hscript"),
             ("tonemapcurve14value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve14pos\"), 0)", "hscript"),
             ("tonemapcurve15value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve15pos\"), 0)", "hscript"),
             ("tonemapcurve16value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve16pos\"), 0)", "hscript"),
             ("tonemapcurve17value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve17pos\"), 0)", "hscript"),
             ("tonemapcurve18value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve18pos\"), 0)", "hscript"),
             ("tonemapcurve19value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve19pos\"), 0)", "hscript"),
             ("tonemapcurve20value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve20pos\"), 0)", "hscript"),
             ("tonemapcurve21value", "primuv(\"sopnet/tonemap_curve\", 0, \"P\", 1, ch(\"tonemapcurve21pos\"), 0)", "hscript"),
         ],
    ),
    dict(path="/stage/usdrender_rop1", type="usdrender_rop",
         pos=(2.156, -20.27),
         color=(0.65, 0.4, 0.5),
         inputs=[[0, "editcontextoptions1", 0]],
         stored=[
             ("execute", ["0"]),
             ("renderpreview", ["0"]),
             ("executebackground", ["0"]),
             ("renderdialog", ["0"]),
             ("trange", ["off"]),
             ("f", [null, null, "1"]),
             ("foffset", ["0", "0", "1"]),
             ("allframesatonce", ["off"]),
             ("take", ["_current_"]),
             ("loppath", [""]),
             ("override_camera", [""]),
             ("outputimage", [""]),
             ("outputimagewarning", ["Warning: When Render All Frames With a Single Process is enabled,\nthe Override Output Image parameter must pass a time-varying value\nto husk. To do this, make sure the image path uses a backslash in\nfront of a time varying variable such as \"\\\\\\$F\"."]),
             ("override_res", [""]),
             ("res_scale", ["100"]),
             ("res_scale_menu", ["0"]),
             ("res_user", ["1280", "720"]),
             ("res_userMenu", ["0"]),
             ("_tabs", ["0", "0", "0"]),
             ("_husk_tabs", ["0", "0", "0", "0", "0", "0"]),
             ("husk_enable_headlight", ["off"]),
             ("husk_headlight", ["distant"]),
             ("husk_dopopulationmask", ["off"]),
             ("husk_populationmask", [""]),
             ("husk_rendersettingsandcams", ["on"]),
             ("husk_purpose", ["geometry,render"]),
             ("husk_complexity", ["veryhigh"]),
             ("husk_legacyexr", ["off"]),
             ("husk_delegateprod", ["on"]),
             ("husk_restartdelegate", ["off"]),
             ("husk_restartdelegateframes", ["1"]),
             ("dosnapshot", ["on"]),
             ("snapshotinterval", ["300"]),
             ("husk_dotimelimit", ["off"]),
             ("husk_timelimit", ["300"]),
             ("husk_timelimitperimage", ["on"]),
             ("husk_mplayname", ["$HIPNAME"]),
             ("husk_mplay", ["off"]),
             ("husk_mplayaovs", ["-"]),
             ("husk_mplayzoom", ["100"]),
             ("husk_mplayzoommenu", ["0"]),
             ("husk_tprerender", ["on"]),
             ("husk_prerender", [""]),
             ("husk_tpreframe", ["on"]),
             ("husk_preframe", [""]),
             ("husk_tpostframe", ["on"]),
             ("husk_postframe", [""]),
             ("husk_tpostrender", ["on"]),
             ("husk_postrender", [""]),
             ("husk_tile", ["off"]),
             ("husk_tilecount", ["4", "4"]),
             ("husk_tileindex", ["0"]),
             ("husk_tilesuffix", ["_tile%02d"]),
             ("husk_debug", ["off"]),
             ("verbose", ["0"]),
             ("verbose_menu", ["0"]),
             ("vexprofile", ["0"]),
             ("windowsconsole", [""]),
             ("husk_usdtrace", [""]),
             ("husk_chromefile", [""]),
             ("husk_log", ["off"]),
             ("husk_logappend", ["off"]),
             ("husk_stdout", [""]),
             ("husk_stderr", [""]),
             ("husk_slapcomp", ["0"]),
             ("runcommand", ["on"]),
             ("rendercommand", ["husk"]),
             ("dorenderexisting", ["off"]),
             ("renderexisting", [""]),
             ("resolvercontext", ["`chs(strcat(opcreator(\".\"), \"/resolvercontextassetpath\"))`"]),
             ("resolvercontextstringcount", ["0"]),
             ("variantselectioncount", ["0"]),
             ("soho_foreground", ["off"]),
             ("alfprogress", ["off"]),
             ("mkpath", ["on"]),
             ("domaxthreads", ["off"]),
             ("maxthreads", ["-1"]),
             ("initsim", ["off"]),
             ("reportnetwork", ["off"]),
             ("usdexport_group", ["0"]),
             ("deletefiles", ["intempdir"]),
             ("savestyle", ["flattenimplicitlayers"]),
             ("striplayerbreaks", ["off"]),
             ("strippostlayers", ["off"]),
             ("trackprimexistence", ["on"]),
             ("usenetworksafesave", ["on"]),
             ("filtertimesamples", ["always"]),
             ("filtertimesamplespadding", ["0"]),
             ("extrafiles_group", ["0"]),
             ("savepattern", [""]),
             ("errorsavingimplicitpaths", ["off"]),
             ("savefilesfromdisk", ["on"]),
             ("flattenfilelayers", ["off"]),
             ("flattensoplayers", ["off"]),
             ("outputprocessor_group", ["0"]),
             ("outputprocessors", ["0"]),
             ("savetodirectory_group", ["0"]),
             ("enableoutputprocessor_savetodirectory", ["on"]),
             ("savetodirectory_directory", ["$HOUDINI_TEMP_DIR/usd_renders/$RENDERID"]),
             ("simplerelativepaths_group", ["0"]),
             ("enableoutputprocessor_simplerelativepaths", ["on"]),
             ("matchoutputextension_group", ["0"]),
             ("enableoutputprocessor_matchoutputextension", ["on"]),
             ("layermetadata_group", ["0"]),
             ("defaultprim", [""]),
             ("requiredefaultprim", ["off"]),
             ("savetimeinfo", ["on"]),
             ("clearhoudinicustomdata", ["off"]),
             ("ensuremetricsset", ["on"]),
             ("contextoptions_group", ["0"]),
             ("setropcook", ["on"]),
             ("optioncount", ["1"]),
             ("tprerender", ["on"]),
             ("prerender", [""]),
             ("lprerender", ["hscript"]),
             ("tpreframe", ["on"]),
             ("preframe", [""]),
             ("lpreframe", ["hscript"]),
             ("tpostframe", ["on"]),
             ("postframe", [""]),
             ("lpostframe", ["hscript"]),
             ("tpostrender", ["on"]),
             ("postrender", [""]),
             ("lpostrender", ["hscript"]),
             ("optiongroup1", ["0"]),
             ("optionenable1", ["on"]),
             ("optionname1", [""]),
             ("optiontype1", ["string"]),
             ("optionstrvalue1", [""]),
             ("optionfloatvalue1", ["0"]),
         ],
         exprs=[
             ("f1", "$FSTART", "hscript"),
             ("f2", "$FEND", "hscript"),
             ("renderer", "\"BRAY_HdKarma\" + ifs(strmatch(chs(\"../karmarendersettings1/engine\"), \"xpu\"), \"XPU\", \"\")", "hscript"),
             ("rendersettings", "chs(\\\"../karmarendersettings1/primpath\\\")", "hscript"),
             ("outputimageshowwarning", "pwd().evalParm(\"allframesatonce\") != 0 and pwd().evalParm(\"outputimage\") != '' and pwd().evalParm(\"outputimage\") == hou.text.expandHuskFilePath(pwd().evalParm(\"outputimage\")) and pwd().evalParm(\"outputimage\") != 'ip' and pwd().evalParm(\"outputimage\") != 'md'", "python"),
             ("husk_instantshutter", "1 - ch(\"../karmarendersettings1/enablemblur\")", "hscript"),
         ],
    ),
    dict(path="/stage/primitive1", type="primitive",
         pos=(-4.399, 2.154),
         color=(0.8, 0.8, 0.8),
         stored=[
             ("primpath", ["/shot/geometry"]),
             ("primkind", ["group"]),
             ("parentprimtype", ["UsdGeomXform"]),
             ("primtype", ["UsdGeomXform"]),
             ("specifier", ["def"]),
         ],
    ),
    dict(path="/stage/graftbranches1", type="graftbranches",
         pos=(2.172, -16.867),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "renderproduct1", 0], [1, "lightmixer1", 0]],
         stored=[
             ("primpath", ["/shot"]),
             ("primkind", ["__automatic__"]),
             ("parentprimtype", ["UsdGeomXform"]),
             ("specifier", ["def"]),
             ("makeuniquepaths", ["off"]),
             ("destasparent", ["on"]),
             ("frameoffsetmode", ["offset"]),
             ("frameoffset", ["0"]),
             ("primcount", ["1"]),
             ("primgroup1", ["0"]),
             ("enable1", ["on"]),
             ("srcprimpath1", ["/"]),
             ("dstprimpath1", ["/"]),
             ("keepposition1", ["on"]),
             ("keepmaterial1", ["on"]),
         ],
    ),
    dict(path="/stage/graftbranches2", type="graftbranches",
         pos=(-4.4, -4.203),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "primitive1", 0], [1, "filecache1", 0]],
         stored=[
             ("primpath", ["/shot/geometry"]),
             ("primkind", ["__automatic__"]),
             ("parentprimtype", ["UsdGeomXform"]),
             ("specifier", ["def"]),
             ("makeuniquepaths", ["off"]),
             ("destasparent", ["on"]),
             ("frameoffsetmode", ["offset"]),
             ("frameoffset", ["0"]),
             ("primcount", ["1"]),
             ("primgroup1", ["0"]),
             ("enable1", ["on"]),
             ("srcprimpath1", ["/"]),
             ("dstprimpath1", ["/"]),
             ("keepposition1", ["on"]),
             ("keepmaterial1", ["on"]),
         ],
    ),
    dict(path="/stage/layerbreak1", type="layerbreak",
         pos=(-3.271, -0.965),
         color=(1.0, 0.3, 0.0),
         inputs=[[0, "primitive1", 0]],
    ),
    dict(path="/stage/filecache1", type="filecache",
         pos=(-3.271, -3.224),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "scene", 0]],
         parms=[
             ("loadfromdisk", ["on"]),
             ("basename", ["filecache1"]),
             ("fmenu", ["fstartend"]),
         ],
         stored=[
             ("Local", ["1"]),
             ("contextoptions_group2", ["0"]),
             ("optioncount", ["0"]),
         ],
         exprs=[
             ("f1", "$FSTART", "hscript"),
             ("f2", "$FEND", "hscript"),
         ],
    ),
    dict(path="/stage/rendersettings1", type="rendersettings",
         pos=(-0.823, -12.862),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "prune1", 0]],
         exprs=[
             ("resolution2", "pythonexprf(\"__import__('loputils').computeResolutionParameter(True, False)\")", "hscript"),
         ],
    ),
    dict(path="/stage/prune1", type="prune",
         pos=(-0.823, -11.733),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "karmarendersettings1", 0]],
         stored=[
             ("pruneunselected", ["off"]),
             ("target", ["0"]),
             ("target_prims", ["1"]),
             ("num_rules", ["1"]),
             ("createasovers", ["off"]),
             ("doexclusions", ["off"]),
             ("exclude_prims", ["1"]),
             ("exclude_rules", ["1"]),
             ("options", ["0"]),
             ("method", ["makeinvisible"]),
             ("prune", ["1"]),
             ("prunerestrictions", [""]),
             ("prunepointinstances", ["off"]),
             ("pruneancestors", ["off"]),
             ("pruneclassprims", ["off"]),
             ("collectiongroup", ["0"]),
             ("createcollection", ["off"]),
             ("collectionprimpath", ["/collections"]),
             ("collectionname", ["pruned"]),
             ("enable1", ["on"]),
             ("targetmethod1", ["primpattern"]),
             ("primpattern1", [""]),
             ("bboxcontainment1", ["inside"]),
             ("bboxsize1", ["0", "0", "0"]),
             ("bboxcenter1", ["0", "0", "0"]),
             ("primtype1", ["UsdGeomMesh"]),
             ("primkind1", [""]),
             ("primpurpose1", ["default"]),
             ("vexpression1", [""]),
             ("excludeenable1", ["on"]),
             ("excludetargetmethod1", ["primpattern"]),
             ("excludeprimpattern1", [""]),
             ("excludebboxcontainment1", ["inside"]),
             ("excludebboxsize1", ["0", "0", "0"]),
             ("excludebboxcenter1", ["0", "0", "0"]),
             ("excludeprimtype1", ["UsdGeomMesh"]),
             ("excludeprimkind1", [""]),
             ("excludeprimpurpose1", ["default"]),
             ("excludevexpression1", [""]),
         ],
    ),
    dict(path="/stage/configurelayer1", type="configurelayer",
         pos=(-4.4, -6.462),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "materiallibrary1", 0]],
         stored=[
             ("setsavepath", ["off"]),
             ("savepath", [""]),
             ("setdefaultprim", ["off"]),
             ("defaultprim", [""]),
             ("setcomment", ["off"]),
             ("comment", [""]),
             ("setstarttime", ["off"]),
             ("setendtime", ["off"]),
             ("settimepersecond", ["off"]),
             ("setframespersecond", ["off"]),
             ("setupaxis", ["off"]),
             ("upaxis", ["z"]),
             ("setmetersperunit", ["off"]),
             ("metersperunit", ["0.01"]),
             ("setrendersettings", ["off"]),
             ("rendersettings", [""]),
             ("customdatacount", ["0"]),
             ("stagevariablescount", ["0"]),
             ("setstagemetadata", ["on"]),
             ("flattenop", ["none"]),
             ("startnewlayer", ["off"]),
             ("setinputlayerexplicit", ["on"]),
         ],
         exprs=[
             ("starttime", "$FSTART", "hscript"),
             ("endtime", "$FEND", "hscript"),
             ("timepersecond", "$FPS", "hscript"),
             ("framespersecond", "$FPS", "hscript"),
         ],
    ),
    dict(path="/stage/switch1", type="switch",
         pos=(-0.823, -9.474),
         color=(0.8, 1.0, 0.7),
         inputs=[[0, "camera1", 0], [1, "camera3", 0], [2, "camera4", 0]],
         stored=[
             ("chooseinputbyname", ["off"]),
             ("input", ["0"]),
             ("selectinputname", [""]),
             ("selectinputvalue", [""]),
             ("badinput", ["ignore"]),
             ("fallback", ["0"]),
             ("selectfallbackname", [""]),
             ("inputname", ["`opinput(\".\", @input)`"]),
         ],
    ),
    dict(path="/stage/configurelayer2", type="configurelayer",
         pos=(-0.447, -6.914),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "materiallibrary1", 0]],
         stored=[
             ("setsavepath", ["off"]),
             ("savepath", [""]),
             ("setdefaultprim", ["off"]),
             ("defaultprim", [""]),
             ("setcomment", ["off"]),
             ("comment", [""]),
             ("setstarttime", ["off"]),
             ("setendtime", ["off"]),
             ("settimepersecond", ["off"]),
             ("setframespersecond", ["off"]),
             ("setupaxis", ["off"]),
             ("upaxis", ["z"]),
             ("setmetersperunit", ["off"]),
             ("metersperunit", ["0.01"]),
             ("setrendersettings", ["off"]),
             ("rendersettings", [""]),
             ("customdatacount", ["0"]),
             ("stagevariablescount", ["0"]),
             ("setstagemetadata", ["on"]),
             ("flattenop", ["none"]),
             ("startnewlayer", ["off"]),
             ("setinputlayerexplicit", ["on"]),
         ],
         exprs=[
             ("starttime", "$FSTART", "hscript"),
             ("endtime", "$FEND", "hscript"),
             ("timepersecond", "$FPS", "hscript"),
             ("framespersecond", "$FPS", "hscript"),
         ],
    ),
    dict(path="/stage/camera3", type="camera",
         pos=(-0.447, -8.043),
         color=(0.3, 0.55, 0.75),
         inputs=[[0, "configurelayer2", 0]],
         parms=[
             ("primpath", ["/shot/cameras/$OS"]),
             ("aperture", ["setratio"]),
         ],
    ),
    dict(path="/stage/configurelayer3", type="configurelayer",
         pos=(2.377, -7.366),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "materiallibrary1", 0]],
         stored=[
             ("setsavepath", ["off"]),
             ("savepath", [""]),
             ("setdefaultprim", ["off"]),
             ("defaultprim", [""]),
             ("setcomment", ["off"]),
             ("comment", [""]),
             ("setstarttime", ["off"]),
             ("setendtime", ["off"]),
             ("settimepersecond", ["off"]),
             ("setframespersecond", ["off"]),
             ("setupaxis", ["off"]),
             ("upaxis", ["z"]),
             ("setmetersperunit", ["off"]),
             ("metersperunit", ["0.01"]),
             ("setrendersettings", ["off"]),
             ("rendersettings", [""]),
             ("customdatacount", ["0"]),
             ("stagevariablescount", ["0"]),
             ("setstagemetadata", ["on"]),
             ("flattenop", ["none"]),
             ("startnewlayer", ["off"]),
             ("setinputlayerexplicit", ["on"]),
         ],
         exprs=[
             ("starttime", "$FSTART", "hscript"),
             ("endtime", "$FEND", "hscript"),
             ("timepersecond", "$FPS", "hscript"),
             ("framespersecond", "$FPS", "hscript"),
         ],
    ),
    dict(path="/stage/camera4", type="camera",
         pos=(2.377, -8.495),
         color=(0.3, 0.55, 0.75),
         inputs=[[0, "configurelayer3", 0]],
         parms=[
             ("primpath", ["/shot/cameras/$OS"]),
             ("aperture", ["setratio"]),
         ],
    ),
    dict(path="/stage/renderproduct1", type="renderproduct",
         pos=(-0.823, -13.992),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "rendersettings1", 0]],
         parms=[
             ("orderedVars", ["/Render/Products/Vars/Beauty"]),
         ],
         exprs=[
             ("resolution2", "pythonexprf(\"__import__('loputils').computeResolutionParameter(True, False)\")", "hscript"),
         ],
    ),
    dict(path="/stage/editcontextoptions1", type="editcontextoptions",
         pos=(2.156, -19.141),
         flags=["display"],
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "graftbranches1", 0]],
         stored=[
             ("createoptionsblock", ["off"]),
             ("optioncount", ["1"]),
             ("tbsetcount", ["1"]),
             ("pmsetcount", ["1"]),
             ("optiongroup1", ["0"]),
             ("optionenable1", ["on"]),
             ("optionname1", [""]),
             ("optiontype1", ["string"]),
             ("optionstrvalue1", [""]),
             ("optionfloatvalue1", ["0"]),
             ("tbsetgroup1", ["0"]),
             ("tbset1optioncount", ["1"]),
             ("tbset1optiongroup1", ["0"]),
             ("tbset1optionname1", [""]),
             ("tbset1optiontype1", ["string"]),
             ("tbset1optionstrvalue1", [""]),
             ("tbset1optionfloatvalue1", ["0"]),
             ("pmsetgroup1", ["0"]),
             ("pmoptiondrivervalue1", [""]),
             ("pmoptiontestpattern1", [""]),
             ("pmset1optioncount", ["1"]),
             ("pmset1optiongroup1", ["0"]),
             ("pmset1optionname1", [""]),
             ("pmset1optiontype1", ["string"]),
             ("pmset1optionstrvalue1", [""]),
             ("pmset1optionfloatvalue1", ["0"]),
         ],
         exprs=[
             ("tboptionrange11", "$FSTART", "hscript"),
             ("tboptionrange12", "$FEND", "hscript"),
         ],
    ),
    dict(path="/tasks/topnet1", type="topnet",
         pos=(0.0, 0.0),
         color=(0.8, 0.8, 0.8),
         stored=[
             ("cookcontrolssection", ["0"]),
             ("generatestatic", ["0"]),
             ("cookbutton", ["0"]),
             ("dirtybutton", ["0"]),
             ("cancelbutton", ["0"]),
             ("taskgraphsection", ["0"]),
             ("checkpointformat", ["1"]),
             ("taskgraphfile", ["$HIP/$HIPNAME.taskgraph.$F.py"]),
             ("savetaskgraph", ["0"]),
             ("loadtaskgraph", ["0"]),
             ("taskgraphautosave", ["off"]),
             ("taskgraphsaverate", ["10"]),
             ("checkpointfile", ["$HIP/$HIPNAME.checkpoint.json"]),
             ("loadcheckpoint", ["0"]),
             ("checkpointload", ["0"]),
             ("checkpointenabled", ["off"]),
             ("checkpointrate", ["10"]),
             ("savegraphattribs", ["on"]),
             ("schedulersection", ["0"]),
             ("topscheduler", ["localscheduler"]),
             ("usedefaultlabel", ["off"]),
             ("defaultlabel", ["$OS.`@pdg_index`"]),
             ("regenerationtype", ["0"]),
             ("evaluationtime", ["0"]),
             ("customtime", ["0"]),
             ("savescenefile", ["on"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR", type="subnet",
         pos=(-0.718, 0.992),
         flags=["material"],
         color=(0.8, 0.8, 0.8),
    ),
    dict(path="/stage/materiallibrary1/BASIC", type="subnet",
         pos=(-0.718, -0.815),
         flags=["material"],
         color=(0.8, 0.8, 0.8),
    ),
    dict(path="/stage/materiallibrary1/GLASS", type="subnet",
         pos=(-0.718, -2.679),
         flags=["display", "material", "render"],
         color=(0.8, 0.8, 0.8),
    ),
    dict(path="/stage/LENS/kma_physicallens1", type="kma_physicallens",
         pos=(2.548, 8.97),
         flags=["display", "material", "render"],
         color=(0.8, 0.8, 0.8),
         parms=[
             ("bokeh_shape", ["poly"]),
             ("numsides", ["5"]),
             ("bokeh_rot", ["77.8"]),
             ("curv_type", ["quadratic"]),
             ("curvature", ["-0.01"]),
             ("aberration", ["0.01"]),
             ("lens_exposure", ["0.803"]),
             ("vignetting", ["1"]),
         ],
         stored=[
             ("aramp1pos", ["0"]),
             ("aramp1value", ["1"]),
             ("aramp1interp", ["linear"]),
             ("aramp2pos", ["1"]),
             ("aramp2value", ["0"]),
             ("aramp2interp", ["linear"]),
             ("toffset_ramp1pos", ["0"]),
             ("toffset_ramp1value", ["0"]),
             ("toffset_ramp1interp", ["linear"]),
             ("toffset_ramp2pos", ["1"]),
             ("toffset_ramp2value", ["1"]),
             ("toffset_ramp2interp", ["linear"]),
             ("shutter_curve1pos", ["1"]),
             ("shutter_curve1value", ["1"]),
             ("shutter_curve1interp", ["linear"]),
         ],
    ),
    dict(path="/tasks/topnet1/localscheduler", type="localscheduler",
         pos=(0.0, 0.0),
         flags=["display", "render"],
         color=(0.478, 0.478, 0.478),
         stored=[
             ("local_envmulti", ["0"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/BASIC/inputs", type="subinput",
         pos=(-4.54, 0.038),
         flags=["display", "render"],
         color=(0.8, 0.8, 0.8),
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxstandard_surface", type="mtlxstandard_surface",
         pos=(-6.373, 8.875),
         color=(0.8, 0.8, 0.8),
         inputs=[[6, "ramp1", 0], [40, "mtlxbump1", 0]],
         parms=[
             ("base_color", ["0.0989999994635582", "0.0989999994635582", "0.0989999994635582"]),
             ("specular_roughness", ["0.6"]),
         ],
         stored=[
             ("signature", ["default"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/GLASS/inputs", type="subinput",
         pos=(-4.54, 0.038),
         flags=["display", "render"],
         color=(0.8, 0.8, 0.8),
    ),
    dict(path="/stage/materiallibrary1/BASIC/mtlxstandard_surface", type="mtlxstandard_surface",
         pos=(-0.288, 0.038),
         color=(0.8, 0.8, 0.8),
         parms=[
             ("base_color", ["0", "0", "0"]),
             ("specular_roughness", ["0.624"]),
         ],
         stored=[
             ("signature", ["default"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxdisplacement", type="mtlxdisplacement",
         pos=(-10.088, 2.954),
         color=(0.8, 0.8, 0.8),
         stored=[
             ("signature", ["default"]),
             ("displacement", ["0"]),
             ("displacement_vector3", ["0", "0", "0"]),
             ("scale", ["1"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/GLASS/mtlxstandard_surface", type="mtlxstandard_surface",
         pos=(-0.288, 0.038),
         color=(0.8, 0.8, 0.8),
         parms=[
             ("base", ["0"]),
             ("base_color", ["0.8998457789421082", "0.9437633156776428", "1"]),
             ("specular_roughness", ["0"]),
             ("transmission", ["1"]),
         ],
         stored=[
             ("signature", ["default"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/BASIC/mtlxdisplacement", type="mtlxdisplacement",
         pos=(-0.288, -2.433),
         color=(0.8, 0.8, 0.8),
         stored=[
             ("signature", ["default"]),
             ("displacement", ["0"]),
             ("displacement_vector3", ["0", "0", "0"]),
             ("scale", ["1"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/Material_Outputs_and_AOVs", type="suboutput",
         pos=(-3.717, 5.313),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxstandard_surface", 0], [1, "mtlxdisplacement", 0], [2, "material_properties", 0]],
         stored=[
             ("name1", ["surface"]),
             ("label1", [""]),
             ("name2", ["displacement"]),
             ("label2", [""]),
             ("name3", [""]),
             ("label3", [""]),
             ("name4", [""]),
             ("label4", [""]),
             ("name5", [""]),
             ("label5", [""]),
             ("name6", [""]),
             ("label6", [""]),
             ("name7", [""]),
             ("label7", [""]),
             ("name8", [""]),
             ("label8", [""]),
             ("name9", [""]),
             ("label9", [""]),
             ("name10", [""]),
             ("label10", [""]),
             ("name11", [""]),
             ("label11", [""]),
             ("name12", [""]),
             ("label12", [""]),
             ("name13", [""]),
             ("label13", [""]),
             ("name14", [""]),
             ("label14", [""]),
             ("name15", [""]),
             ("label15", [""]),
             ("name16", [""]),
             ("label16", [""]),
             ("name17", [""]),
             ("label17", [""]),
             ("name18", [""]),
             ("label18", [""]),
             ("name19", [""]),
             ("label19", [""]),
             ("name20", [""]),
             ("label20", [""]),
             ("name21", [""]),
             ("label21", [""]),
             ("name22", [""]),
             ("label22", [""]),
             ("name23", [""]),
             ("label23", [""]),
             ("name24", [""]),
             ("label24", [""]),
             ("name25", [""]),
             ("label25", [""]),
             ("name26", [""]),
             ("label26", [""]),
             ("name27", [""]),
             ("label27", [""]),
             ("name28", [""]),
             ("label28", [""]),
             ("name29", [""]),
             ("label29", [""]),
             ("name30", [""]),
             ("label30", [""]),
             ("name31", [""]),
             ("label31", [""]),
             ("name32", [""]),
             ("label32", [""]),
             ("name33", [""]),
             ("label33", [""]),
             ("name34", [""]),
             ("label34", [""]),
             ("name35", [""]),
             ("label35", [""]),
             ("name36", [""]),
             ("label36", [""]),
             ("name37", [""]),
             ("label37", [""]),
             ("name38", [""]),
             ("label38", [""]),
             ("name39", [""]),
             ("label39", [""]),
             ("name40", [""]),
             ("label40", [""]),
             ("name41", [""]),
             ("label41", [""]),
             ("name42", [""]),
             ("label42", [""]),
             ("name43", [""]),
             ("label43", [""]),
             ("name44", [""]),
             ("label44", [""]),
             ("name45", [""]),
             ("label45", [""]),
             ("name46", [""]),
             ("label46", [""]),
             ("name47", [""]),
             ("label47", [""]),
             ("name48", [""]),
             ("label48", [""]),
             ("name49", [""]),
             ("label49", [""]),
             ("name50", [""]),
             ("label50", [""]),
             ("name51", [""]),
             ("label51", [""]),
             ("name52", [""]),
             ("label52", [""]),
             ("name53", [""]),
             ("label53", [""]),
             ("name54", [""]),
             ("label54", [""]),
             ("name55", [""]),
             ("label55", [""]),
             ("name56", [""]),
             ("label56", [""]),
             ("name57", [""]),
             ("label57", [""]),
             ("name58", [""]),
             ("label58", [""]),
             ("name59", [""]),
             ("label59", [""]),
             ("name60", [""]),
             ("label60", [""]),
             ("name61", [""]),
             ("label61", [""]),
             ("name62", [""]),
             ("label62", [""]),
             ("name63", [""]),
             ("label63", [""]),
             ("name64", [""]),
             ("label64", [""]),
         ],
    ),
    dict(path="/stage/materiallibrary1/GLASS/mtlxdisplacement", type="mtlxdisplacement",
         pos=(-0.288, -2.433),
         color=(0.8, 0.8, 0.8),
         stored=[
             ("signature", ["default"]),
             ("displacement", ["0"]),
             ("displacement_vector3", ["0", "0", "0"]),
             ("scale", ["1"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/BASIC/Material_Outputs_and_AOVs", type="suboutput",
         pos=(6.682, -1.013),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxstandard_surface", 0], [1, "mtlxdisplacement", 0], [2, "material_properties", 0]],
         stored=[
             ("name1", ["surface"]),
             ("label1", [""]),
             ("name2", ["displacement"]),
             ("label2", [""]),
             ("name3", [""]),
             ("label3", [""]),
             ("name4", [""]),
             ("label4", [""]),
             ("name5", [""]),
             ("label5", [""]),
             ("name6", [""]),
             ("label6", [""]),
             ("name7", [""]),
             ("label7", [""]),
             ("name8", [""]),
             ("label8", [""]),
             ("name9", [""]),
             ("label9", [""]),
             ("name10", [""]),
             ("label10", [""]),
             ("name11", [""]),
             ("label11", [""]),
             ("name12", [""]),
             ("label12", [""]),
             ("name13", [""]),
             ("label13", [""]),
             ("name14", [""]),
             ("label14", [""]),
             ("name15", [""]),
             ("label15", [""]),
             ("name16", [""]),
             ("label16", [""]),
             ("name17", [""]),
             ("label17", [""]),
             ("name18", [""]),
             ("label18", [""]),
             ("name19", [""]),
             ("label19", [""]),
             ("name20", [""]),
             ("label20", [""]),
             ("name21", [""]),
             ("label21", [""]),
             ("name22", [""]),
             ("label22", [""]),
             ("name23", [""]),
             ("label23", [""]),
             ("name24", [""]),
             ("label24", [""]),
             ("name25", [""]),
             ("label25", [""]),
             ("name26", [""]),
             ("label26", [""]),
             ("name27", [""]),
             ("label27", [""]),
             ("name28", [""]),
             ("label28", [""]),
             ("name29", [""]),
             ("label29", [""]),
             ("name30", [""]),
             ("label30", [""]),
             ("name31", [""]),
             ("label31", [""]),
             ("name32", [""]),
             ("label32", [""]),
             ("name33", [""]),
             ("label33", [""]),
             ("name34", [""]),
             ("label34", [""]),
             ("name35", [""]),
             ("label35", [""]),
             ("name36", [""]),
             ("label36", [""]),
             ("name37", [""]),
             ("label37", [""]),
             ("name38", [""]),
             ("label38", [""]),
             ("name39", [""]),
             ("label39", [""]),
             ("name40", [""]),
             ("label40", [""]),
             ("name41", [""]),
             ("label41", [""]),
             ("name42", [""]),
             ("label42", [""]),
             ("name43", [""]),
             ("label43", [""]),
             ("name44", [""]),
             ("label44", [""]),
             ("name45", [""]),
             ("label45", [""]),
             ("name46", [""]),
             ("label46", [""]),
             ("name47", [""]),
             ("label47", [""]),
             ("name48", [""]),
             ("label48", [""]),
             ("name49", [""]),
             ("label49", [""]),
             ("name50", [""]),
             ("label50", [""]),
             ("name51", [""]),
             ("label51", [""]),
             ("name52", [""]),
             ("label52", [""]),
             ("name53", [""]),
             ("label53", [""]),
             ("name54", [""]),
             ("label54", [""]),
             ("name55", [""]),
             ("label55", [""]),
             ("name56", [""]),
             ("label56", [""]),
             ("name57", [""]),
             ("label57", [""]),
             ("name58", [""]),
             ("label58", [""]),
             ("name59", [""]),
             ("label59", [""]),
             ("name60", [""]),
             ("label60", [""]),
             ("name61", [""]),
             ("label61", [""]),
             ("name62", [""]),
             ("label62", [""]),
             ("name63", [""]),
             ("label63", [""]),
             ("name64", [""]),
             ("label64", [""]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/material_properties", type="kma_material_properties",
         pos=(-10.088, 1.3),
         color=(0.8, 0.8, 0.8),
    ),
    dict(path="/stage/materiallibrary1/GLASS/Material_Outputs_and_AOVs", type="suboutput",
         pos=(6.682, -1.013),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxstandard_surface", 0], [1, "mtlxdisplacement", 0], [2, "material_properties", 0]],
         stored=[
             ("name1", ["surface"]),
             ("label1", [""]),
             ("name2", ["displacement"]),
             ("label2", [""]),
             ("name3", [""]),
             ("label3", [""]),
             ("name4", [""]),
             ("label4", [""]),
             ("name5", [""]),
             ("label5", [""]),
             ("name6", [""]),
             ("label6", [""]),
             ("name7", [""]),
             ("label7", [""]),
             ("name8", [""]),
             ("label8", [""]),
             ("name9", [""]),
             ("label9", [""]),
             ("name10", [""]),
             ("label10", [""]),
             ("name11", [""]),
             ("label11", [""]),
             ("name12", [""]),
             ("label12", [""]),
             ("name13", [""]),
             ("label13", [""]),
             ("name14", [""]),
             ("label14", [""]),
             ("name15", [""]),
             ("label15", [""]),
             ("name16", [""]),
             ("label16", [""]),
             ("name17", [""]),
             ("label17", [""]),
             ("name18", [""]),
             ("label18", [""]),
             ("name19", [""]),
             ("label19", [""]),
             ("name20", [""]),
             ("label20", [""]),
             ("name21", [""]),
             ("label21", [""]),
             ("name22", [""]),
             ("label22", [""]),
             ("name23", [""]),
             ("label23", [""]),
             ("name24", [""]),
             ("label24", [""]),
             ("name25", [""]),
             ("label25", [""]),
             ("name26", [""]),
             ("label26", [""]),
             ("name27", [""]),
             ("label27", [""]),
             ("name28", [""]),
             ("label28", [""]),
             ("name29", [""]),
             ("label29", [""]),
             ("name30", [""]),
             ("label30", [""]),
             ("name31", [""]),
             ("label31", [""]),
             ("name32", [""]),
             ("label32", [""]),
             ("name33", [""]),
             ("label33", [""]),
             ("name34", [""]),
             ("label34", [""]),
             ("name35", [""]),
             ("label35", [""]),
             ("name36", [""]),
             ("label36", [""]),
             ("name37", [""]),
             ("label37", [""]),
             ("name38", [""]),
             ("label38", [""]),
             ("name39", [""]),
             ("label39", [""]),
             ("name40", [""]),
             ("label40", [""]),
             ("name41", [""]),
             ("label41", [""]),
             ("name42", [""]),
             ("label42", [""]),
             ("name43", [""]),
             ("label43", [""]),
             ("name44", [""]),
             ("label44", [""]),
             ("name45", [""]),
             ("label45", [""]),
             ("name46", [""]),
             ("label46", [""]),
             ("name47", [""]),
             ("label47", [""]),
             ("name48", [""]),
             ("label48", [""]),
             ("name49", [""]),
             ("label49", [""]),
             ("name50", [""]),
             ("label50", [""]),
             ("name51", [""]),
             ("label51", [""]),
             ("name52", [""]),
             ("label52", [""]),
             ("name53", [""]),
             ("label53", [""]),
             ("name54", [""]),
             ("label54", [""]),
             ("name55", [""]),
             ("label55", [""]),
             ("name56", [""]),
             ("label56", [""]),
             ("name57", [""]),
             ("label57", [""]),
             ("name58", [""]),
             ("label58", [""]),
             ("name59", [""]),
             ("label59", [""]),
             ("name60", [""]),
             ("label60", [""]),
             ("name61", [""]),
             ("label61", [""]),
             ("name62", [""]),
             ("label62", [""]),
             ("name63", [""]),
             ("label63", [""]),
             ("name64", [""]),
             ("label64", [""]),
         ],
    ),
    dict(path="/stage/materiallibrary1/BASIC/material_properties", type="kma_material_properties",
         pos=(-0.288, -3.872),
         color=(0.8, 0.8, 0.8),
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxunifiednoise3d1", type="mtlxunifiednoise3d",
         pos=(-15.4, 10.357),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxmultiply1", 0]],
         stored=[
             ("position", ["0", "0", "0"]),
             ("freq", ["1", "1", "1"]),
             ("offset", ["7", "7", "7"]),
             ("jitter", ["1"]),
             ("type", ["3"]),
             ("outmin", ["0"]),
             ("outmax", ["1"]),
             ("clampoutput", ["on"]),
             ("octaves", ["3"]),
             ("lacunarity", ["3.01"]),
             ("diminish", ["0.5"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/GLASS/material_properties", type="kma_material_properties",
         pos=(-0.288, -3.872),
         color=(0.8, 0.8, 0.8),
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxposition1", type="mtlxposition",
         pos=(-20.712, 9.302),
         color=(0.8, 0.8, 0.8),
         stored=[
             ("space", ["object"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxmultiply1", type="mtlxmultiply",
         pos=(-18.056, 9.377),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxposition1", 0]],
         stored=[
             ("signature", ["vector3"]),
             ("in1", ["0"]),
             ("in1_bsdfC", [""]),
             ("in1_bsdfF", [""]),
             ("in1_color3", ["0", "0", "0"]),
             ("in1_color3FA", ["0", "0", "0"]),
             ("in1_color4", ["0", "0", "0", "0"]),
             ("in1_color4FA", ["0", "0", "0", "0"]),
             ("in1_edfC", [""]),
             ("in1_edfF", [""]),
             ("in1_matrix33", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in1_matrix44", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in1_vdfC", [""]),
             ("in1_vdfF", [""]),
             ("in1_vector2", ["0", "0"]),
             ("in1_vector2FA", ["0", "0"]),
             ("in1_vector3", ["0", "0", "0"]),
             ("in1_vector3FA", ["0", "0", "0"]),
             ("in1_vector4", ["0", "0", "0", "0"]),
             ("in1_vector4FA", ["0", "0", "0", "0"]),
             ("in2", ["1"]),
             ("in2_bsdfC", ["1", "1", "1"]),
             ("in2_color3", ["1", "1", "1"]),
             ("in2_color4", ["1", "1", "1", "1"]),
             ("in2_edfC", ["1", "1", "1"]),
             ("in2_matrix33", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in2_matrix44", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in2_vdfC", ["1", "1", "1"]),
             ("in2_vector2", ["1", "1"]),
             ("in2_vector3", ["4.8", "4.8", "4.8"]),
             ("in2_vector4", ["1", "1", "1", "1"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/ramp1", type="rampparm",
         pos=(-12.744, 9.677),
         color=(1.0, 1.0, 0.4),
         inputs=[[0, "mtlxunifiednoise3d1", 0]],
         parms=[
             ("shader_rendermask", ["karma"]),
         ],
         stored=[
             ("parmscope", ["shaderparm"]),
             ("parmaccess", [""]),
             ("parmname", ["ramp"]),
             ("parmprefix", [""]),
             ("parmpostfix", [""]),
             ("parmlabel", [""]),
             ("ramptype", ["rgb"]),
             ("rampcolortype", ["rgb"]),
             ("rampbasisdefault", ["linear"]),
             ("rampcolordefault", ["2"]),
             ("rampfloatdefault", ["2"]),
             ("useasparmdefiner", ["off"]),
             ("rampshowcontrolsdefault", ["on"]),
             ("disablewhen", [""]),
             ("hidewhen", [""]),
             ("callback", [""]),
             ("help", [""]),
             ("rampcolordefault1pos", ["0"]),
             ("rampcolordefault1c", ["0.07999999821186066", "0.07999999821186066", "0.07999999821186066"]),
             ("rampcolordefault1interp", ["linear"]),
             ("rampcolordefault2pos", ["1"]),
             ("rampcolordefault2c", ["1", "1", "1"]),
             ("rampcolordefault2interp", ["linear"]),
             ("rampfloatdefault1pos", ["0"]),
             ("rampfloatdefault1value", ["0"]),
             ("rampfloatdefault1interp", ["linear"]),
             ("rampfloatdefault2pos", ["1"]),
             ("rampfloatdefault2value", ["1"]),
             ("rampfloatdefault2interp", ["linear"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxunifiednoise3d2", type="mtlxunifiednoise3d",
         pos=(-20.965, 6.209),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxmultiply2", 0]],
         stored=[
             ("position", ["0", "0", "0"]),
             ("freq", ["1", "1", "1"]),
             ("offset", ["1.6", "1.6", "1.6"]),
             ("jitter", ["1"]),
             ("type", ["2"]),
             ("outmin", ["0"]),
             ("outmax", ["1"]),
             ("clampoutput", ["on"]),
             ("octaves", ["3"]),
             ("lacunarity", ["3.72"]),
             ("diminish", ["0.5"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxmultiply2", type="mtlxmultiply",
         pos=(-23.368, 5.587),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxposition1", 0]],
         stored=[
             ("signature", ["vector3"]),
             ("in1", ["0"]),
             ("in1_bsdfC", [""]),
             ("in1_bsdfF", [""]),
             ("in1_color3", ["0", "0", "0"]),
             ("in1_color3FA", ["0", "0", "0"]),
             ("in1_color4", ["0", "0", "0", "0"]),
             ("in1_color4FA", ["0", "0", "0", "0"]),
             ("in1_edfC", [""]),
             ("in1_edfF", [""]),
             ("in1_matrix33", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in1_matrix44", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in1_vdfC", [""]),
             ("in1_vdfF", [""]),
             ("in1_vector2", ["0", "0"]),
             ("in1_vector2FA", ["0", "0"]),
             ("in1_vector3", ["0", "0", "0"]),
             ("in1_vector3FA", ["0", "0", "0"]),
             ("in1_vector4", ["0", "0", "0", "0"]),
             ("in1_vector4FA", ["0", "0", "0", "0"]),
             ("in2", ["1"]),
             ("in2_bsdfC", ["1", "1", "1"]),
             ("in2_color3", ["1", "1", "1"]),
             ("in2_color4", ["1", "1", "1", "1"]),
             ("in2_edfC", ["1", "1", "1"]),
             ("in2_matrix33", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in2_matrix44", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in2_vdfC", ["1", "1", "1"]),
             ("in2_vector2", ["1", "1"]),
             ("in2_vector3", ["48.8", "48.8", "48.8"]),
             ("in2_vector4", ["1", "1", "1", "1"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxmultiply3", type="mtlxmultiply",
         pos=(-18.069, 6.403),
         flags=["display", "render"],
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxunifiednoise3d2", 0], [1, "ramp1", 0]],
         stored=[
             ("signature", ["default"]),
             ("in1", ["0"]),
             ("in1_bsdfC", [""]),
             ("in1_bsdfF", [""]),
             ("in1_color3", ["0", "0", "0"]),
             ("in1_color3FA", ["0", "0", "0"]),
             ("in1_color4", ["0", "0", "0", "0"]),
             ("in1_color4FA", ["0", "0", "0", "0"]),
             ("in1_edfC", [""]),
             ("in1_edfF", [""]),
             ("in1_matrix33", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in1_matrix44", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in1_vdfC", [""]),
             ("in1_vdfF", [""]),
             ("in1_vector2", ["0", "0"]),
             ("in1_vector2FA", ["0", "0"]),
             ("in1_vector3", ["0", "0", "0"]),
             ("in1_vector3FA", ["0", "0", "0"]),
             ("in1_vector4", ["0", "0", "0", "0"]),
             ("in1_vector4FA", ["0", "0", "0", "0"]),
             ("in2", ["1"]),
             ("in2_bsdfC", ["1", "1", "1"]),
             ("in2_color3", ["1", "1", "1"]),
             ("in2_color4", ["1", "1", "1", "1"]),
             ("in2_edfC", ["1", "1", "1"]),
             ("in2_matrix33", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in2_matrix44", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in2_vdfC", ["1", "1", "1"]),
             ("in2_vector2", ["1", "1"]),
             ("in2_vector3", ["1", "1", "1"]),
             ("in2_vector4", ["1", "1", "1", "1"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxbump1", type="mtlxbump",
         pos=(-10.774, 5.662),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxadd1", 0]],
         stored=[
             ("height", ["0"]),
             ("scale", ["0.005"]),
             ("normal", ["0", "0", "0"]),
             ("tangent", ["0", "0", "0"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxunifiednoise3d3", type="mtlxunifiednoise3d",
         pos=(-20.939, 2.318),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxmultiply4", 0]],
         stored=[
             ("position", ["0", "0", "0"]),
             ("freq", ["1", "1", "1"]),
             ("offset", ["0", "0", "0"]),
             ("jitter", ["1"]),
             ("type", ["0"]),
             ("outmin", ["0"]),
             ("outmax", ["0.2"]),
             ("clampoutput", ["on"]),
             ("octaves", ["4"]),
             ("lacunarity", ["3.72"]),
             ("diminish", ["0.5"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxmultiply4", type="mtlxmultiply",
         pos=(-23.403, 2.721),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxposition1", 0]],
         stored=[
             ("signature", ["vector3"]),
             ("in1", ["0"]),
             ("in1_bsdfC", [""]),
             ("in1_bsdfF", [""]),
             ("in1_color3", ["0", "0", "0"]),
             ("in1_color3FA", ["0", "0", "0"]),
             ("in1_color4", ["0", "0", "0", "0"]),
             ("in1_color4FA", ["0", "0", "0", "0"]),
             ("in1_edfC", [""]),
             ("in1_edfF", [""]),
             ("in1_matrix33", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in1_matrix44", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in1_vdfC", [""]),
             ("in1_vdfF", [""]),
             ("in1_vector2", ["0", "0"]),
             ("in1_vector2FA", ["0", "0"]),
             ("in1_vector3", ["0", "0", "0"]),
             ("in1_vector3FA", ["0", "0", "0"]),
             ("in1_vector4", ["0", "0", "0", "0"]),
             ("in1_vector4FA", ["0", "0", "0", "0"]),
             ("in2", ["1"]),
             ("in2_bsdfC", ["1", "1", "1"]),
             ("in2_color3", ["1", "1", "1"]),
             ("in2_color4", ["1", "1", "1", "1"]),
             ("in2_edfC", ["1", "1", "1"]),
             ("in2_matrix33", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in2_matrix44", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in2_vdfC", ["1", "1", "1"]),
             ("in2_vector2", ["1", "1"]),
             ("in2_vector3", ["188.8", "188.8", "188.8"]),
             ("in2_vector4", ["1", "1", "1", "1"]),
         ],
    ),
    dict(path="/stage/materiallibrary1/FLOOR/mtlxadd1", type="mtlxadd",
         pos=(-14.962, 4.857),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "mtlxmultiply3", 0], [1, "mtlxunifiednoise3d3", 0]],
         stored=[
             ("signature", ["default"]),
             ("in1", ["0"]),
             ("in1_bsdf", [""]),
             ("in1_color3", ["0", "0", "0"]),
             ("in1_color3FA", ["0", "0", "0"]),
             ("in1_color4", ["0", "0", "0", "0"]),
             ("in1_color4FA", ["0", "0", "0", "0"]),
             ("in1_edf", [""]),
             ("in1_matrix33", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in1_matrix33FA", ["1", "0", "0", "0", "1", "0", "0", "0", "1"]),
             ("in1_matrix44", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in1_matrix44FA", ["1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "0", "0", "0", "1"]),
             ("in1_vdf", [""]),
             ("in1_vector2", ["0", "0"]),
             ("in1_vector2FA", ["0", "0"]),
             ("in1_vector3", ["0", "0", "0"]),
             ("in1_vector3FA", ["0", "0", "0"]),
             ("in1_vector4", ["0", "0", "0", "0"]),
             ("in1_vector4FA", ["0", "0", "0", "0"]),
             ("in2", ["0"]),
             ("in2_bsdf", [""]),
             ("in2_color3", ["0", "0", "0"]),
             ("in2_color4", ["0", "0", "0", "0"]),
             ("in2_edf", [""]),
             ("in2_matrix33", ["0", "0", "0", "0", "0", "0", "0", "0", "0"]),
             ("in2_matrix44", ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"]),
             ("in2_vdf", [""]),
             ("in2_vector2", ["0", "0"]),
             ("in2_vector3", ["0", "0", "0"]),
             ("in2_vector4", ["0", "0", "0", "0"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/add_coverage_attrib", type="attribcreate::2.0",
         pos=(-1.799, 3.951),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "bend1", 0]],
         stored=[
             ("group", [""]),
             ("grouptype", ["guess"]),
             ("encodenames", ["off"]),
             ("numattr", ["1"]),
             ("enable1", ["on"]),
             ("name1", ["coverage_attrib"]),
             ("existing1", ["better"]),
             ("createvarmap1", ["off"]),
             ("varname1", [""]),
             ("class1", ["point"]),
             ("savetoinfo1", ["off"]),
             ("type1", ["float"]),
             ("typeinfo1", ["guess"]),
             ("precision1", ["auto"]),
             ("size1", ["1"]),
             ("default1v", ["0", "0", "0", "0"]),
             ("writevalues1", ["on"]),
             ("uselocal1", ["on"]),
             ("value1v", ["0", "0", "0", "0"]),
             ("string1", [""]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/attribwrangle1", type="attribwrangle",
         pos=(5.544, 1.918),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "scatter1", 0]],
         parms=[
             ("snippet", ["@pscale = fit01(rand(@ptnum),0.2,0.7);"]),
         ],
         stored=[
             ("bindings", ["0"]),
             ("groupbindings", ["0"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/bend1", type="bend",
         pos=(0.461, -0.868),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "name2", 0]],
         parms=[
             ("bend", ["39.83356062538854"]),
         ],
         stored=[
             ("taperprofile1pos", ["0"]),
             ("taperprofile1value", ["1"]),
             ("taperprofile1interp", ["linear"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/box1", type="box",
         pos=(-4.623, 6.662),
         color=(0.8, 0.8, 0.8),
         stored=[
             ("type", ["polymesh"]),
             ("surftype", ["quads"]),
             ("consolidatepts", ["on"]),
             ("size", ["1", "1", "1"]),
             ("t", ["0", "0", "0"]),
             ("r", ["0", "0", "0"]),
             ("scale", ["1"]),
             ("divrate", ["4", "4", "4"]),
             ("orderrate", ["4", "4", "4"]),
             ("dodivs", ["off"]),
             ("divs", ["3", "3", "3"]),
             ("rebar", ["off"]),
             ("orientedbbox", ["off"]),
             ("vertexnormals", ["off"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/copytopoints1", type="copytopoints::2.0",
         pos=(4.414, 0.94),
         color=(1.0, 0.65, 0.1),
         inputs=[[0, "sphere1", 0], [1, "attribwrangle1", 0]],
         stored=[
             ("sourcegroup", [""]),
             ("sourcegrouptype", ["guess"]),
             ("targetgroup", [""]),
             ("useidattrib", ["off"]),
             ("idattrib", ["name"]),
             ("pack", ["off"]),
             ("pivot", ["centroid"]),
             ("viewportlod", ["full"]),
             ("transform", ["on"]),
             ("useimplicitn", ["on"]),
             ("resettargetattribs", ["0"]),
             ("targetattribs", ["3"]),
             ("useapply1", ["on"]),
             ("applyto1", ["points"]),
             ("applymethod1", ["copy"]),
             ("applyattribs1", ["*,^v,^Alpha,^N,^up,^pscale,^scale,^orient,^rot,^pivot,^trans,^transform"]),
             ("useapply2", ["on"]),
             ("applyto2", ["points"]),
             ("applymethod2", ["mult"]),
             ("applyattribs2", ["Alpha"]),
             ("useapply3", ["on"]),
             ("applyto3", ["points"]),
             ("applymethod3", ["add"]),
             ("applyattribs3", ["v"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/copytopoints2", type="copytopoints::2.0",
         pos=(-3.211, 0.714),
         color=(1.0, 0.65, 0.1),
         inputs=[[0, "transform_from_centroid1", 0], [1, "scatteralign1", 0]],
         stored=[
             ("sourcegroup", [""]),
             ("sourcegrouptype", ["guess"]),
             ("targetgroup", [""]),
             ("useidattrib", ["off"]),
             ("idattrib", ["name"]),
             ("pack", ["off"]),
             ("pivot", ["centroid"]),
             ("viewportlod", ["full"]),
             ("transform", ["on"]),
             ("useimplicitn", ["on"]),
             ("resettargetattribs", ["0"]),
             ("targetattribs", ["3"]),
             ("useapply1", ["on"]),
             ("applyto1", ["points"]),
             ("applymethod1", ["copy"]),
             ("applyattribs1", ["*,^v,^Alpha,^N,^up,^pscale,^scale,^orient,^rot,^pivot,^trans,^transform"]),
             ("useapply2", ["on"]),
             ("applyto2", ["points"]),
             ("applymethod2", ["mult"]),
             ("applyattribs2", ["Alpha"]),
             ("useapply3", ["on"]),
             ("applyto3", ["points"]),
             ("applymethod3", ["add"]),
             ("applyattribs3", ["v"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/grid1", type="grid",
         pos=(-1.799, 7.34),
         color=(0.8, 0.8, 0.8),
         stored=[
             ("type", ["poly"]),
             ("surftype", ["quads"]),
             ("orient", ["zx"]),
             ("size", ["2", "2"]),
             ("t", ["0", "0", "0.45648467540740967"]),
             ("r", ["0", "0", "0"]),
             ("rows", ["50"]),
             ("cols", ["50"]),
             ("orderu", ["4"]),
             ("orderv", ["4"]),
             ("interpu", ["on"]),
             ("interpv", ["on"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/isooffset1", type="isooffset",
         pos=(5.544, 4.177),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "sphere1", 0]],
         stored=[
             ("output", ["fogvolume"]),
             ("tetratype", ["skeleton"]),
             ("mode", ["rayintersect"]),
             ("name", [""]),
             ("offset", ["0"]),
             ("buildpolysoup", ["off"]),
             ("switcher", ["0", "0", "0"]),
             ("uniformsamples", ["max"]),
             ("samplediv", ["50"]),
             ("divs", ["10", "10", "10"]),
             ("divsize", ["0.1"]),
             ("overrideoutput", ["off"]),
             ("isodiv", ["10", "10", "10"]),
             ("overridebounds", ["off"]),
             ("padbounds", ["off"]),
             ("min", ["-1", "-1", "-1"]),
             ("max", ["1", "1", "1"]),
             ("tol", ["0.001"]),
             ("laserscan", ["on"]),
             ("fixsigns", ["on"]),
             ("forcebounds", ["on"]),
             ("invert", ["off"]),
             ("numneighbour", ["1"]),
             ("sweepalpha", ["2"]),
             ("sweepcount", ["3"]),
             ("filemode", ["none"]),
             ("filename", ["./sdf$F4.simdata"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/merge1", type="merge",
         pos=(0.555, -5.423),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "name1", 0], [1, "bend1", 0], [2, "transform2", 0]],
    ),
    dict(path="/stage/scene/sopnet/create/name1", type="name",
         pos=(-3.211, -0.416),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "copytopoints2", 0]],
         stored=[
             ("attribname", ["name"]),
             ("class", ["primitive"]),
             ("donamefromgroup", ["off"]),
             ("namefromgroupmask", ["piece*"]),
             ("numnames", ["1"]),
             ("numrenames", ["0"]),
             ("group1", [""]),
             ("name1", ["box"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/name2", type="name",
         pos=(-1.799, 6.21),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "grid1", 0]],
         stored=[
             ("attribname", ["name"]),
             ("class", ["primitive"]),
             ("donamefromgroup", ["off"]),
             ("namefromgroupmask", ["piece*"]),
             ("numnames", ["1"]),
             ("numrenames", ["0"]),
             ("group1", [""]),
             ("name1", ["floor"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/name3", type="name",
         pos=(4.097, -4.427),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "copytopoints1", 0]],
         stored=[
             ("attribname", ["name"]),
             ("class", ["primitive"]),
             ("donamefromgroup", ["off"]),
             ("namefromgroupmask", ["piece*"]),
             ("numnames", ["1"]),
             ("numrenames", ["0"]),
             ("group1", [""]),
             ("name1", ["spheres"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/output0", type="output",
         pos=(0.626, -7.497),
         flags=["display", "render"],
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "merge1", 0]],
         stored=[
             ("outputidx", ["0"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/paint_coverage_attrib", type="attribpaint",
         pos=(-1.799, 2.822),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "add_coverage_attrib", 0]],
         parms=[
             ("stroke_attrib", ["coverage_attrib"]),
             ("stroke_float", ["1"]),
             ("stroke_int", ["1"]),
             ("isectgeo", [""]),
             ("activestrokegeo", [""]),
             ("unsavedbakedgeo", [""]),
         ],
         stored=[
             ("stroke_numstrokes", ["0"]),
             ("numattribs", ["1"]),
             ("attribname1", ["coverage_attrib"]),
             ("attribtype1", ["float"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/polybevel1", type="polybevel::3.0",
         pos=(-4.623, 3.274),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "polyextrude2", 0]],
         stored=[
             ("group", [""]),
             ("grouptype", ["guess"]),
             ("ignoregroup", ["0"]),
             ("ignorebridgededges", ["on"]),
             ("ignoresharededges", ["off"]),
             ("ignoreflatedges", ["off"]),
             ("ignoreflatpoints", ["off"]),
             ("ignoreinlinepoints", ["off"]),
             ("flatangle", ["2"]),
             ("offsettingsection", ["0"]),
             ("offset", ["0.001"]),
             ("useoffsetscale", ["unscaled"]),
             ("pointscaleattr", ["pscale"]),
             ("sliding", ["auto"]),
             ("asymtol", ["0.5"]),
             ("slideedges", [""]),
             ("collisionsandlimits", ["0"]),
             ("detectcollisions", ["on"]),
             ("restrictslides", ["on"]),
             ("limit", ["individually"]),
             ("stopatslideend", ["on"]),
             ("stopatpinches", ["on"]),
             ("pinchangle", ["0"]),
             ("stopatcollisions", ["on"]),
             ("filletsection", ["0"]),
             ("filletshape", ["round"]),
             ("divisions", ["3"]),
             ("profilesampling", ["uniform"]),
             ("convexity", ["1"]),
             ("profilesource", ["basic"]),
             ("profilegroup", ["0"]),
             ("profilescale", ["1"]),
             ("reverseprofile", ["off"]),
             ("symmetrizeprofile", ["on"]),
             ("profiledirection", [""]),
             ("profileramp", ["2"]),
             ("flatboost", ["30"]),
             ("outputgroupssection", ["0"]),
             ("useptfilletgroup", ["off"]),
             ("ptfilletgroup", ["pointfilletpolys"]),
             ("useptfilletedges", ["off"]),
             ("ptfilletedges", ["pointfilletedges"]),
             ("useedgefilletgroup", ["off"]),
             ("edgeprims", ["edgefilletpolys"]),
             ("useoffsetedges", ["off"]),
             ("offsetedges", ["offsetedges"]),
             ("useoffsetpoints", ["off"]),
             ("offsetpoints", ["offsetpoints"]),
             ("usemergedpoints", ["off"]),
             ("mergedpoints", ["mergedpoints"]),
             ("profileramp1pos", ["0"]),
             ("profileramp1value", ["0.5"]),
             ("profileramp1interp", ["catmull-rom"]),
             ("profileramp2pos", ["1"]),
             ("profileramp2value", ["0.5"]),
             ("profileramp2interp", ["catmull-rom"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/polyextrude1", type="polyextrude::2.0",
         pos=(-4.623, 5.533),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "box1", 0]],
         stored=[
             ("group", [""]),
             ("splittype", ["elements"]),
             ("usesplitgroup", ["off"]),
             ("splitgroup", [""]),
             ("extrusionmode", ["primnormal"]),
             ("ptnormalsrc", ["precompute"]),
             ("ptnormalattrib", ["N"]),
             ("dist", ["0"]),
             ("inset", ["0.052"]),
             ("twist", ["0"]),
             ("divs", ["1"]),
             ("spinetype", ["straight"]),
             ("xformsection", ["0"]),
             ("xformfront", ["off"]),
             ("xformspace", ["local"]),
             ("rst", ["srt"]),
             ("xyz", ["xyz"]),
             ("translate", ["0", "0", "0"]),
             ("rotate", ["0", "0", "0"]),
             ("scale", ["1", "1", "1"]),
             ("shear", ["0", "0", "0"]),
             ("pivotxformsection", ["0"]),
             ("pivot", ["0", "0", "0"]),
             ("pivotrotate", ["0", "0", "0"]),
             ("prexformsection", ["0"]),
             ("prexform_rst", ["srt"]),
             ("prexform_xyz", ["xyz"]),
             ("prexform_translate", ["0", "0", "0"]),
             ("prexform_rotate", ["0", "0", "0"]),
             ("prexform_scale", ["1", "1", "1"]),
             ("prexform_shear", ["0", "0", "0"]),
             ("outputsection", ["0"]),
             ("outputfront", ["on"]),
             ("outputfrontgrp", ["on"]),
             ("frontgrp", ["extrudeFront"]),
             ("outputback", ["off"]),
             ("outputbackgrp", ["off"]),
             ("backgrp", ["extrudeBack"]),
             ("outputside", ["on"]),
             ("outputsidegrp", ["off"]),
             ("sidegrp", ["extrudeSide"]),
             ("outputfrontseamgrp", ["off"]),
             ("frontseamgrp", ["extrudeFrontSeam"]),
             ("outputbackseamgrp", ["off"]),
             ("backseamgrp", ["extrudeBackSeam"]),
             ("preservegroups", ["on"]),
             ("insettingsection", ["0"]),
             ("limitinset", ["on"]),
             ("commonlimit", ["on"]),
             ("normalsection", ["0"]),
             ("addvertexnomrals", ["off"]),
             ("cuspangle", ["60"]),
             ("cuspfront", ["on"]),
             ("cuspback", ["on"]),
             ("uvssection", ["0"]),
             ("genuvs", ["on"]),
             ("uvstyle", ["proprtional"]),
             ("uvscaling", ["matchuv"]),
             ("shapecontrolsection", ["0"]),
             ("frontmagnitude", ["1"]),
             ("backmagnitude", ["1"]),
             ("frontstiffness", ["0"]),
             ("backstiffness", ["0"]),
             ("interpolation", ["rotatingframe"]),
             ("spacing", ["arclengthuniform"]),
             ("externalspinesection", ["0"]),
             ("reversespinedirection", ["off"]),
             ("axialrotation", ["0"]),
             ("frontblend", ["0.1"]),
             ("backblend", ["0.1"]),
             ("thicknesssection", ["0"]),
             ("thicknessscale", ["1"]),
             ("usethicknessattrib", ["on"]),
             ("thicknessattrib", ["thickness"]),
             ("usethicknessramp", ["on"]),
             ("thicknessramp", ["2"]),
             ("twistsection", ["0"]),
             ("usetwistattrib", ["on"]),
             ("twistattrib", ["twist"]),
             ("usetwistramp", ["on"]),
             ("twistramp", ["2"]),
             ("twistscale", ["180"]),
             ("localattribs", ["0"]),
             ("uselocalzscaleattrib", ["off"]),
             ("localzscaleattrib", ["zscale"]),
             ("uselocalinsetscaleattrib", ["off"]),
             ("localinsetscaleattrib", ["insetscale"]),
             ("uselocaltwistattrib", ["off"]),
             ("localtwistscaleattrib", ["twistscale"]),
             ("uselocaldivsattrib", ["off"]),
             ("locadivscaleattrib", ["divsscale"]),
             ("localframeattribs", ["0"]),
             ("uselocalxattrib", ["off"]),
             ("localxattrib", ["localx"]),
             ("uselocalzattirb", ["off"]),
             ("localzattirb", ["localz"]),
             ("uselocalctrattrib", ["off"]),
             ("localctrattrib", ["localctr"]),
             ("thicknessramp1pos", ["0"]),
             ("thicknessramp1value", ["1"]),
             ("thicknessramp1interp", ["catmull-rom"]),
             ("thicknessramp2pos", ["1"]),
             ("thicknessramp2value", ["1"]),
             ("thicknessramp2interp", ["catmull-rom"]),
             ("twistramp1pos", ["0"]),
             ("twistramp1value", ["0.5"]),
             ("twistramp1interp", ["catmull-rom"]),
             ("twistramp2pos", ["1"]),
             ("twistramp2value", ["0.5"]),
             ("twistramp2interp", ["catmull-rom"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/polyextrude2", type="polyextrude::2.0",
         pos=(-4.623, 4.403),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "polyextrude1", 0]],
         stored=[
             ("group", ["extrudeFront"]),
             ("splittype", ["components"]),
             ("usesplitgroup", ["off"]),
             ("splitgroup", [""]),
             ("extrusionmode", ["primnormal"]),
             ("ptnormalsrc", ["precompute"]),
             ("ptnormalattrib", ["N"]),
             ("dist", ["-0.035"]),
             ("inset", ["-0.002"]),
             ("twist", ["0"]),
             ("divs", ["1"]),
             ("spinetype", ["straight"]),
             ("xformsection", ["0"]),
             ("xformfront", ["off"]),
             ("xformspace", ["local"]),
             ("rst", ["srt"]),
             ("xyz", ["xyz"]),
             ("translate", ["0", "0", "0"]),
             ("rotate", ["0", "0", "0"]),
             ("scale", ["1", "1", "1"]),
             ("shear", ["0", "0", "0"]),
             ("pivotxformsection", ["0"]),
             ("pivot", ["0", "0", "0"]),
             ("pivotrotate", ["0", "0", "0"]),
             ("prexformsection", ["0"]),
             ("prexform_rst", ["srt"]),
             ("prexform_xyz", ["xyz"]),
             ("prexform_translate", ["0", "0", "0"]),
             ("prexform_rotate", ["0", "0", "0"]),
             ("prexform_scale", ["1", "1", "1"]),
             ("prexform_shear", ["0", "0", "0"]),
             ("outputsection", ["0"]),
             ("outputfront", ["on"]),
             ("outputfrontgrp", ["off"]),
             ("frontgrp", ["extrudeFront"]),
             ("outputback", ["off"]),
             ("outputbackgrp", ["off"]),
             ("backgrp", ["extrudeBack"]),
             ("outputside", ["on"]),
             ("outputsidegrp", ["off"]),
             ("sidegrp", ["extrudeSide"]),
             ("outputfrontseamgrp", ["off"]),
             ("frontseamgrp", ["extrudeFrontSeam"]),
             ("outputbackseamgrp", ["off"]),
             ("backseamgrp", ["extrudeBackSeam"]),
             ("preservegroups", ["on"]),
             ("insettingsection", ["0"]),
             ("limitinset", ["on"]),
             ("commonlimit", ["on"]),
             ("normalsection", ["0"]),
             ("addvertexnomrals", ["off"]),
             ("cuspangle", ["60"]),
             ("cuspfront", ["on"]),
             ("cuspback", ["on"]),
             ("uvssection", ["0"]),
             ("genuvs", ["on"]),
             ("uvstyle", ["proprtional"]),
             ("uvscaling", ["matchuv"]),
             ("shapecontrolsection", ["0"]),
             ("frontmagnitude", ["1"]),
             ("backmagnitude", ["1"]),
             ("frontstiffness", ["0"]),
             ("backstiffness", ["0"]),
             ("interpolation", ["rotatingframe"]),
             ("spacing", ["arclengthuniform"]),
             ("externalspinesection", ["0"]),
             ("reversespinedirection", ["off"]),
             ("axialrotation", ["0"]),
             ("frontblend", ["0.1"]),
             ("backblend", ["0.1"]),
             ("thicknesssection", ["0"]),
             ("thicknessscale", ["1"]),
             ("usethicknessattrib", ["on"]),
             ("thicknessattrib", ["thickness"]),
             ("usethicknessramp", ["on"]),
             ("thicknessramp", ["2"]),
             ("twistsection", ["0"]),
             ("usetwistattrib", ["on"]),
             ("twistattrib", ["twist"]),
             ("usetwistramp", ["on"]),
             ("twistramp", ["2"]),
             ("twistscale", ["180"]),
             ("localattribs", ["0"]),
             ("uselocalzscaleattrib", ["off"]),
             ("localzscaleattrib", ["zscale"]),
             ("uselocalinsetscaleattrib", ["off"]),
             ("localinsetscaleattrib", ["insetscale"]),
             ("uselocaltwistattrib", ["off"]),
             ("localtwistscaleattrib", ["twistscale"]),
             ("uselocaldivsattrib", ["off"]),
             ("locadivscaleattrib", ["divsscale"]),
             ("localframeattribs", ["0"]),
             ("uselocalxattrib", ["off"]),
             ("localxattrib", ["localx"]),
             ("uselocalzattirb", ["off"]),
             ("localzattirb", ["localz"]),
             ("uselocalctrattrib", ["off"]),
             ("localctrattrib", ["localctr"]),
             ("thicknessramp1pos", ["0"]),
             ("thicknessramp1value", ["1"]),
             ("thicknessramp1interp", ["catmull-rom"]),
             ("thicknessramp2pos", ["1"]),
             ("thicknessramp2value", ["1"]),
             ("thicknessramp2interp", ["catmull-rom"]),
             ("twistramp1pos", ["0"]),
             ("twistramp1value", ["0.5"]),
             ("twistramp1interp", ["catmull-rom"]),
             ("twistramp2pos", ["1"]),
             ("twistramp2value", ["0.5"]),
             ("twistramp2interp", ["catmull-rom"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/scatter1", type="scatter::2.0",
         pos=(5.544, 3.048),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "isooffset1", 0]],
         stored=[
             ("group", [""]),
             ("generateby", ["bydensity"]),
             ("indepvoxel", ["off"]),
             ("forcetotal", ["on"]),
             ("npts", ["10"]),
             ("densityscale", ["10"]),
             ("usedensityattrib", ["off"]),
             ("densityattrib", ["density"]),
             ("useareaattrib", ["off"]),
             ("areaattrib", ["area"]),
             ("useareaforvolumes", ["off"]),
             ("usedensitytexture", ["off"]),
             ("densitytexture", ["default.pic"]),
             ("uvattrib", ["uv"]),
             ("primcountattrib", ["count"]),
             ("useemergencylimit", ["on"]),
             ("emergencylimit", ["1e6"]),
             ("seed", ["0"]),
             ("overrideprimseed", ["off"]),
             ("primseedattrib", ["primid"]),
             ("randomizeorder", ["on"]),
             ("relaxpoints", ["on"]),
             ("relaxiterations", ["10"]),
             ("usegeometricnormals", ["off"]),
             ("scaleradiiby", ["1"]),
             ("usemaxradius", ["on"]),
             ("maxradius", ["10"]),
             ("useprimnumattrib", ["off"]),
             ("primnumattrib", ["sourceprim"]),
             ("useprimuvwattrib", ["off"]),
             ("primuvwattrib", ["sourceprimuv"]),
             ("useoutputdensityattrib", ["off"]),
             ("outputdensityattrib", ["density"]),
             ("useoutputradiusattrib", ["off"]),
             ("outputradiusattrib", ["pscale"]),
             ("useoutputidattrib", ["off"]),
             ("outputidattrib", ["id"]),
             ("radiusintexturespace", ["off"]),
             ("pointattribs", ["*"]),
             ("vertattribs", ["N uv*"]),
             ("primattribs", [""]),
             ("detailattribs", [""]),
             ("detailattribsasdetail", [""]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/scatteralign1", type="scatteralign",
         pos=(-1.799, 1.692),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "paint_coverage_attrib", 0]],
         parms=[
             ("seed", ["7"]),
             ("coverage", ["1"]),
             ("coveragescalemode", ["attrib"]),
             ("maxradius", ["2"]),
             ("uniformscale", ["0.1"]),
             ("perprotrandmax", ["180"]),
         ],
         stored=[
             ("density", ["0"]),
             ("sapcing", ["0"]),
             ("orientation", ["0", "0", "0"]),
             ("noise", ["0"]),
             ("relax", ["0"]),
             ("perprotramp1pos", ["0"]),
             ("perprotramp1value", ["0"]),
             ("perprotramp1interp", ["bspline"]),
             ("perprotramp2pos", ["0.04741379991173744"]),
             ("perprotramp2value", ["0.5333330035209656"]),
             ("perprotramp2interp", ["bspline"]),
             ("perprotramp3pos", ["0.9612069725990295"]),
             ("perprotramp3value", ["0.5333333015441895"]),
             ("perprotramp3interp", ["bspline"]),
             ("perprotramp4pos", ["1"]),
             ("perprotramp4value", ["1"]),
             ("perprotramp4interp", ["bspline"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/sphere1", type="sphere",
         pos=(3.285, 2.37),
         color=(0.8, 0.8, 0.8),
         stored=[
             ("type", ["polymesh"]),
             ("surftype", ["quads"]),
             ("rad", ["0.5", "0.5", "0.5"]),
             ("t", ["0", "0", "0"]),
             ("r", ["0", "0", "0"]),
             ("scale", ["0.2"]),
             ("orient", ["y"]),
             ("freq", ["2"]),
             ("rows", ["50"]),
             ("cols", ["50"]),
             ("orderu", ["4"]),
             ("orderv", ["4"]),
             ("imperfect", ["on"]),
             ("upole", ["off"]),
             ("accurate", ["on"]),
             ("triangularpoles", ["on"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/transform2", type="xform",
         pos=(4.097, -5.556),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "name3", 0]],
         stored=[
             ("group", [""]),
             ("grouptype", ["guess"]),
             ("xOrd", ["srt"]),
             ("rOrd", ["xyz"]),
             ("t", ["0.015749843791127205", "-0.020869553089141846", "-0.06425564736127853"]),
             ("r", ["178.7600245906174", "0", "61.61317466296555"]),
             ("s", ["1", "1", "1"]),
             ("shear", ["0", "0", "0"]),
             ("scale", ["1"]),
             ("p", ["-0.005908165127038956", "0.13525733351707458", "0.0012953802943229675"]),
             ("pr", ["0", "0", "0"]),
             ("prexform_xOrd", ["srt"]),
             ("prexform_rOrd", ["xyz"]),
             ("prexform_t", ["0", "0", "0"]),
             ("prexform_r", ["0", "0", "0"]),
             ("prexform_s", ["1", "1", "1"]),
             ("prexform_shear", ["0", "0", "0"]),
             ("movecentroid", ["0"]),
             ("movepivot", ["0"]),
             ("attribs", ["*"]),
             ("updatenmls", ["off"]),
             ("updateaffectednmls", ["on"]),
             ("vlength", ["on"]),
             ("invertxform", ["off"]),
             ("addattrib", ["off"]),
             ("outputattrib", ["xform"]),
             ("outputmerge", ["post"]),
         ],
    ),
    dict(path="/stage/scene/sopnet/create/transform_from_centroid1", type="xform",
         pos=(-4.623, 2.144),
         color=(0.8, 0.8, 0.8),
         inputs=[[0, "polybevel1", 0]],
         stored=[
             ("group", [""]),
             ("grouptype", ["guess"]),
             ("xOrd", ["srt"]),
             ("rOrd", ["xyz"]),
             ("t", ["0", "0.5", "0"]),
             ("r", ["0", "0", "0"]),
             ("s", ["1", "1", "1"]),
             ("shear", ["0", "0", "0"]),
             ("scale", ["1"]),
             ("pr", ["0", "0", "0"]),
             ("prexform_xOrd", ["srt"]),
             ("prexform_rOrd", ["xyz"]),
             ("prexform_t", ["0", "0", "0"]),
             ("prexform_r", ["0", "0", "0"]),
             ("prexform_s", ["1", "1", "1"]),
             ("prexform_shear", ["0", "0", "0"]),
             ("movecentroid", ["0"]),
             ("movepivot", ["0"]),
             ("attribs", ["*"]),
             ("updatenmls", ["off"]),
             ("updateaffectednmls", ["on"]),
             ("vlength", ["on"]),
             ("invertxform", ["off"]),
             ("addattrib", ["off"]),
             ("outputattrib", ["xform"]),
             ("outputmerge", ["post"]),
         ],
         exprs=[
             ("px", "centroid(0, D_X)", "hscript"),
             ("py", "centroid(0, D_Y)", "hscript"),
             ("pz", "centroid(0, D_Z)", "hscript"),
         ],
    ),
]

# 额外参数界面：Karma 属性页、材质构建器标记、lightmixer 滑杆，按 hip 里存的对话脚本原样压缩
SPARE_BLOB = """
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
"""

# 体积大的参数值：attribpaint 的笔触与烘焙几何、lightmixer 的 delta 记录
BIG_BLOB = """
eNrsvWmz4sbWoPtXOs5XOkJiho7oD5qYhxQz3LjRwSgQCNgMEqjj/vebuZZQLqmqju33+Lwu+3hH2K6nEJC5cj1S5kpp+//+Q7k/
ls5WOR2c/cM7vLa37D/+1//4v//YbE+PJf/T//MPZ3vxto/b+3/t1OJo6LVW7UDrLLzTfTFbnNbn3nWVK3iacdcNsxl03PGz547V
lmPdNGd/mc/4697gtDXmRnd4N42z7i+nRXWeq2ZXZ9vTXpbeDuzOxpu8N/VJ4fP3um5p7WDcXzda19X0pC75d8WvDcRrc4t/jrd6
z+vb971h1Pf+Oj94zqfZU8tZ3wxtc1nle2rX1IKW49wMe3Cczwb8tePN2HffXbOZ7Yy0fGdkhU3TKvRdrdh37WzLudyMYLFfnwfX
dd72jPe9a9RrvG2ncAOfFdxMex+ucgt1k6u9F8N5rx0U7GG9ml3UT8/lUHt3jUK2486zPWPebweV+tzj7fYGYcupanV7rv3Cz83S
a/tNY/BeTltZHpPdOj95rKa193Y4t1tKc6YNNadpaK/+UA9WudNzY+j0+LDvnO6rXPXG+xusvdNj7VXVjqHfFtNJsK5Xw+VsIMbs
3mzo/D3ZgB934a8fl7OeOp8W3cUwcMZG4CzrtXCd2+8X9Wp+w2OwyE3E54gxDflrx1V+E/Bx8Tf82FW96i9zNXUxLe7n3uvEj0u2
gX8v/7vP+9T5rHVezOx7s/7yV7kHb7/ur3N8nKfVJz+usPCq79VQtOGkrsSfp7W7+O6leE+jF6zyg/tyurls6jBO4u8u8+nA3+T1
6wb7m/h+fO+Av6/Ljx3kRV+NA8TR6Q71M2//YT4NHH68yo8/bHiurMNLa+PVxHcHxlm9WfZeXeV1nx975mMxmL7vQ6OB+bz2Jl5r
z914dRucj8tp77R+z0e23tRmE/VW066JMWrtB/zYMeNxua7Og9Rrk9U0e7/VnEnIcz7gOTZtv9b1dWNyWNVPbmu/vtW1gbqd6afW
3rnV7c1zw/Oet5u/drzVnciD/eVWD2p2a3+/NbSNv26IcS/yz3+VW/t9Wby3YS/CjXDMW3uN4X2rzxb7VWPC31u4NYJJlF/z3W6W
3fD+Onqjd916Y6+pW2b7bTW4c/7aq515G/ftd7O5OOvvBR+rbtj0moe7a9QHp4VXy64aPP8PvVXroA00ONaOj+25ttcy7if9jN/N
43ay9YsuldA3rcME3/ue71uH5q3l7IP5dHPiOVPi3+1Zjma13+sBj9eTt2nPYwqvL7zXfpHveq3sQ7M0Cz5zNrxfjHxrz3Nlz3Na
nBf4Z+65m92UivpmNsmupu/5lMfcqxvzhYhp294TV+ZXEc8dP+7TN94+r5m9ixjprYPF+5bsT8Wsyv5Ex7f2TU035uepqtmabUV9
Fm3if25qCm8HH+K7Vztwc/aOVx/Ol+33pU8dXddPuRU/Z7UP8/X2PZ+Lf1p71WsceC5Ni/6K5zJ34LKaTrhnvZ3I24WI4WF+w/Gd
O5Ztec3h/a5P+bib3XfrENC+3Dr2hOernePntgfvg1bTLBmumuq1JrLfHQPHpXXYrGxd03nP4Ji2pY3gzz+Ib8ep0nPM51zhdb7p
V7rd8zvNsdaBt2esjfG78Gc2nJ+Sx8+Hmman8mN+sfUujlcty9v4WLX4Wa0G33v06oe7r+X2V+6FT1zi/sy3rcOjmsyFRPy8zlDk
gv393I6O/1EuWAHG+ru5EGoteq5suZrXaDyqMxwPU3x38zB3Sd+PYvzqznfH73P8j8ZvoQUpVb4fp5fu8TiJc/t7/kp48v5lT77j
/T/x5Ne523Ve6eug1xV5lU/k0SGZR7bIo2WcR4z7mMyjw4/z6Mj/bGgs+934hObn+lef8HN2687PJ+HPk1N2/3Ndp/Hi7pN4dX85
Xgnvur8ULzM9IUq3rQFtG7fjtonr13Ce/fY8HNx6zia6vm3ClrtY8e8Y/Vr/FfHz/XHLm9N43gJzKD6v8HrvPzYuOGZOLxGXWYvP
z+aFP9i9jXCvb++juWBNXRrz4nfGy+ud7re+o/I51um85HOGTrbVGk2qw5Z75Z/R+x1y+t5JXy/7P8W4Bd30XLvlBj/DObxqzr6Z
b3ts+IedMzP6DOfvLbdA46P/cnzMgGWTc5R/Gh/+Z4fP1b53HWHBJFqjzBWax5aRcMsmbtly/lfRfvMPj99vfxPvb/Db30Xnp5/+
/ND9gXnaN8a8bbp2ndracVT4nAOcFsSP97VlnOCv6vz1FX+9o52K80EW26a/Nrt65t3oKF0+nTVvhXi+OxvyvKhv+DqutV/xc4Y4
j8/PE3Ux63p27fHN+cW2Fzlu1GM+0zxb5Of7YZhei7+/WeJrAn6eLp7XwqtjC9Y+djA48DXivXXseg23Fl9jrYM8Fw30ATlnaQ92
0O3x8dQbW7Xx0FhYbXXc39YXfA2kOp1RwZlaCzY+qt5g+KjX6/Qaga+PrCobqrXxuMbPa8NFva2une9cY5PHWtXRcDJojdSCN3g/
mg0vce1583PYt589abGJsWi21eM2eT0QczHoR3ekVvl0fhD1pzpqHY+34f6VnnfDZ4/VvT6wuGpWbThQJ+PW8XIbvq6pOgB87mho
1axRdmMPJwvRhk5bDWwxNxX9axpqpmntW5OazsbvRbetqlM6b41ft4o8jll9ZCx6bbWwXub4upDUCPC4R20w0e1RtsePP7HRYdFv
q5V1uhaBx77YSH3oE2vSt8et7mC4YO2sNl6Iuk699pznxtDPgXUa8T72bXXsjY3HoOnt9+v8p7Yw4Nm2OUX9bNqT3qevY3vSagwm
tjcePobNOn0P1iOifunjbK9pjwdsktVbk2N13Do1b+PgKuoa8P1D68T/rnub6MWQx0uNroOw3oTPqPV4fwfd4XjTnFiD1jhrexPj
MTHPeE7EYwaz4aTHP2cSXzM/Of3Da+aridrCWQr+DNctnBCMwV5gcNYR/2qJfxnwx7v4F0wCTHh/Ac9Y/AfOvLr1mRMIp6fGGfL2
uuHXX+Hy5PTYtIIJ1glr97Pp8bVnfcJzr3Xi63h+7CTc5tUzvw6J2syTXxuf4lywmPXKu+F6EK9jvcdpO+Wv1U/v6DX74z3Pn+IC
6jSn0zrPrxnDdU/UaRazPb+29URb/NV+4JHr6P/+x//7//3P//Gpj97X2zP/9+V63j6U9W27fGyV6/Jwfvyf9cXf3vgh/2f5eNwO
K6ie3h+3y3HrbC//HRXU2vv7FVTx9z+soBp/3grq4lZXnpn2ns9CquX1ozMYHf1KqTC81Xz/NTyEFVFBhbM29neQrKC+xlD1+/zT
5Wf0Ve5VXIjKUXC5WYMfVl8HLX6t17Bq+OLv+1H1Vaw4+BloshNnNlH1/PAqz7P2HTgiK/kZ/DTLt/hMNxDVS56Z1dtiUuVnt1fi
PZvZnL7+qWba9Bget3fiPTwPvn3fJOR9eYvqrvx+frWZjulxe75Sui/sC8bGHTs0f5rJq3DJmMXv42M9ydE2rL0aP2vx72y0uHG9
7NpLfM+Z/ze7NkhbctVgPuUmNo70uOzGi77zEDib3Om4qTupflW/5uKMUJ8kYiBm0+t6sm/ROEHlNHGs+O95UEwd7/H/8s9d7PnV
gf69v+bfNY+r6PTvay6/ghd/0OccP0Nf59x7cUzi++s1UQV+rHKDU3Icq/7KSIwXvwL23gt+lotmHfTzRWWOsrvKFZ+LaU+MHcbV
6h0TecNnEvOZ/U080/n0qYon44vtwAosbWPPX5wHp0V9czIO96FFc2ZS5XO24lmc9a3DOrN9byCfxaxn440/43vuHxx+HrQCce6B
f0Z2sWtar55rvTum9uy6tto352HXXb96ocX/O871TfvaaWSr7Ve3yePG3Xz5i/zRs0QlXdujq3xcFof5ePq+T3TOvJ+uaEttrA3X
Dlz9DHEh41e9mqbNxdWOXwqP4irX0fhyiV/d+nx+LK5qA01v8pUmvzTqY63maDM+4RUT3KWm37WGpm00vaA1An6pNCyt6WiuZtga
nxHz8/xaa2vaVTMuGr8O3DVD1TqO5ovrbdfW3prZ1XqaltXMudYL+KXUPGp9RyvzybzGbC2j8Rm1rem6ZjU1O+CXVmusDRy9ofFl
zNDW25p110aa3tOsgjYKdFurWdrY0UdazdYmtj7VamttqukLrXbRpoG+5lc6beboO3F9n9v6Qat3+dJHP2n1ubYI9ItWP2pLR79p
9UDjS6SnVq9oaz5rF6vF9mveTuyY8NHlsZ2Z+egalXxtNs0+Vu2XU+O5w10Z85n7faGf9SyfpV3n7/mi/bpYm8ZJ7Hgs2697Y3We
PPgsQLzG3xdYK6/24K+t2y9VH/NZf/tVaKzyOswI+edvt+/5UvzTflXqnyt/a1+5NbVJbj59Zfl7nfbbquGui+01Z1mxerw1nQGf
eV9PfKUz0N53V+fXPX6u3i9yY6/5vh+N+kKcP/crqIjbt5a9Py6mi/2Gn6vFbgVfiRxgxfm+e/LYucpXuLdWsMDv5nnWUr+pIpzx
vV3+3vmx/Xaa/FzA/cBdlrYuZmv367e7FXx4dq2pti7nMqvy1fQC9c3XRCx3X2XKpdtpban76r3OwklzVS6NC35FrbunkAW53eWW
r7XVabidGfx4Nb+6hfu37YWtwrPJwlbOM1/NcTcXXm7vFss6+d0ot25e6++vwqHNwuw666pfXywIlVq7w/IGs8ySUZva2ZHR77Cg
s2ejwqS7f75dt9Rhr9t14RbKfrUSnsvLFqv69sEtb/OdoXp8b1tMbbpfbknnp50wGx7qrFopvsOCWb7wdYuf01lerxXd0tC6ttXb
fZBnhVO9OipWN9276pcnPitcNppbHYfr4L1bZs/s/VaNUcXjZ7HsYn1aMLW8MF2F1dZjdVl8dJkyy1muMrwVu2pf1w2Wt9z6qDKv
Xiw+N6m8WbCxG2FmejUd9T4tHFju9mqGFTUcW2rj2pyy4kBvmdXgkK+E2eWxzTK7bGtUvWqepY7Ld41VG4eWqVSny0uYOa9O7HAZ
t9xq2S0dVX24GjO/OGyZlYq52IbzUlhn++6uZWaWmcZYzQzfL3bdr5puZpqvOuH66rnsVN83R5Vd3miro6+hzS4Ho2FWvGfBCM1m
tcT2xVUtzLTZcq02r4MRu9431qhyeq+b6mVfyLOvmWuEma9Sa6uG7TVjh3VfC5Vju+yoy0Hji23uOSUsGRv9Ho7O7pCtH6vMqJjb
6cfsNTP12XbxVXEL+WJwz45fmTlbbc68M+dVZv2+Lb8G3/DAy4VhqW4YhUJG6SyeleMldEuKtR8X6gM/9wx22YtbfOcf3XA5ebv+
vF/wzPK8u7mo4X538nd25RgWJ4v5Ur1XrJp/yeTcUUlf8fFis4LrHy/G3i31nqwU7phT8fcj33FLrw6bvgOz1/K9V3PnFq+F91Tl
6wvb/9IeW7NcyFeC8NGprn3nvli7hVdh1wzt6uPif1n9eVg6Km4z1M/ZvH+17UlYuizm03B2/TJ8z/DssNh7Tkqh7rcb/q0xaYfF
4fq5Difnre1f8sWaW3pfg7Hq5fsj38+FmlnQ7oNjaIbGwr+stTBU18bEeB8ny51/3nydw9z1rmfC6ap08O/eZRbmxppTUK3h0vO/
ehXNVMv9djMMC7mrf7896qPwfLHmqm4+v3xvflreXs8tb/Wu6F18997QO3kvM7dDe/D0fG806d+yfmbpqF/5zMk/5/vbTm7R/bLC
+tU4+CdDWa+y17Opqs9n/8j7Y41v2Xfwzqi52pfnn5frTic4K7ljmHWfb/+UscIwtN1NPyzpXxX/sKp9mWrRd/sqzLdPrld3S0Zn
pYUVu6P5Z2vQDwvabnxXs7NDzr9bbG2WzEmzqWrKduc/Mi0+vmzolcLtfNrxncb2GhYNM8fPX9rg7R9c42GW9ZHaVNfWaeXfLyV/
VDAzh4K6UIp13/etICyb61tXbejzo//c38JRobiYOWEv8DO+7ZtZt1C4W/Vwq75H/tLu581CYO/uoXW25/5sfSuMir2c5mT1znXs
d5pe0Swuc0e7yKxahfVHzUJYcF9dp2j0Rwqzho2CW3a37qU09IMz27mnwqg8dKfjkqVbFba6bvJhae11jyVz2q6z9Tmbc4uwHuk+
clM2zO5zo3K3xJzSwOxP2OBrkHVLy0tRLS23A5ct7KMaFozVsVCqqvMXW3uvV1jMLKx1UfOeOtPGNT8srg+aViyGmXy/oCuPUaH0
Kjh5b+Tc/F7vcXPLmeaxqeaM54Gn6OQWFsbvZSV4hR3VZ4/mzS2M2vN76B/9sm+c3LtZPq87hTDbW5f82bF6Nws91syoFTbx/F25
xTlYZXNqqTkd+aPV+SssnJXRU92eypY/+eLnxtJx33kHVlft+Jer6rmlsDe11YLTvfuHRu1gFmq8QerGWZz8vR7w8S9k5kZoFDzd
d5/zUVjwx44ddrJex/f0sDkqTZb8etMpGGPfVcKsmZ9775zqZryt/zXaHtzccptTQ+9ueL5jXHturj9eaO+9sf3y792tHmZPueGX
Wt583b7h06eCjFX21v7uNYz7l5le7wznX619MariNkUF24UKtqgU70WlmF+7D/Pztzskm8Tx0fX6Zk17/uoMdwiocD2fLu7z6SZs
HR7JKvMYq8xkxySqcs95m4NbR7sm1niigtM4RxXvvajwd6G6LOcfc97Ozbc7AtnE8ReseH/mEF9lVq5keoe6stY3I//aabOyYnXf
deU0KQ79U9dit+rkMlwqx8PF9c/dGetkVtOhpzTWxwV3/t0vK43N8Ev5KgYz//4u9G/Vnj58Kt1+c+o7lRHnpm88lXJZm/pfm3uf
XzDWh7fSzFem/iE/63eUt2HklKrbnflu4dDvVG7BIaeMy0f+eZOgV64WZu+SwkO68O+Ze+9WbdTfGaXyOq7853LQW2WYYRqK78x3
/q0173Uqq0xoKGevyc8R60y3XCnfzLrSnqs3//Fcdm/VpWG2lYE7D/xTOdtdVcrzsK1oj4rqe+q7u6q2rqO2UmqtK77rrbqdiuLz
19f3vemfAodzSXXbynS+b/nP67FTzmRL/PWKsRj6t+mpc8tMtFFfOVR6S/9RGHHemmFfmY82e99fsc5KWWb5909Pg7N/KpY7q8ru
yT+vXNjcfadmcmZTzpv5NfSvq0qnk3n2+ed/aYOC797ynU5Vz/D+3K1a2feeVf66+xjVleLE0Pz7NtfpKOs1fz3ol3T//NXlfG+H
dWV/bFv+1/TF38+vQ4Zy9Z51/9GZ8Nen1shQOtdh03+q684qM3V4fOf2su2f7gpvj1M1Skpo5Lr83J/j3LSHJeWUfff8523PeZEZ
5pRHZtvzTzPen4xz5+O5Wef6/BzudW7V65Lz4nRg/nVS41wecOYTm2/5Vm/Y5ZKhDZ78/Sc+R21Zg05xpe2fSmOVrbGsd53eSpPV
4K0EfLbFXrntvFM4d/Y5Ps94GCw4H+fl0uSi5xSloOvsfdgvykU225eUw7WosYqdX3UKjapeUvh5W2Hl5nF1K43ZPqO49bHCSvZ7
3Skv55z7r4LC8vPt+lYe3fSM4q2OGVaatzadYrHKX79O7AwLnMO2U7TYkMeva1cZf2FbLmz3hqEMj1aVFay80ymKqZuyufHT7Os1
dcrFeYGzrahllp+t96uimePHh4tumffvfuAnwwr/PHcXlFg4mh7KxZ3O/WzX7BIrbEP3VvSr/P2v6rzIlK/+cVVgRX58drIusvzj
cuoUTZW/PqmuC6zUyJ1uBcd78+PnzQIrH8beqrgQ7dXHlwLL6RWvXHgWef/YyOIc5s+dcvXO++cEd85183wrN6avjDJw+PsV/XW+
FVVnwPNjO86zYHg/rwrTG2ejf8kzdXr1ViVf5f3prfnrOZXx7z++h3XF/TrmmWLyJUDxVDXaSruq5llxau3LBWVl9JW34/D2b3h8
ykGPc2l3LLJqkc9hivnVoa1kMlqZ8ZnWclVsBDwemVahykrvcHYr5w3O90BVWMFvTMrlrsf7d+zf+Xhq7XG50Gjx/q+KVT7+w+fo
VtBs0d7SSWfZ1WzYKRUmr5KS654MVsk49q3crL7eSuN4tZiyy7FbMWtwdsJqjZU6jX65fFm+nkp9W6yxoKb2V+XFdfClKO1HnZUu
0/6qUO7qX0qgvRpMLXIulgt7T+keJw32muT6qxJ7vjy+Gqk1mBLy95e8BudslXOOu14uz9TXQbF2rQbLZ2+sU85m9YNSfy746z2T
t2c0GnhKvp5tsOKxZHeK4zP//MGev//V2w5u5azN21N0a3VWfl+Ht8J5xfl8v/L2L+1Ruez4+y+l53K/MuPNuFz+Kr6+lNPjZTF1
txnfil897l+21LNY/rDgr3cFFxcLi2WtAuf1F2fPqlmscAjH5WK+yuNx2T1MFnT7k06xvOTxqi72Jgut/KRcqujcT60/4fGtPGed
Aqtx/9xyTWel7m5+K65V7ufXcqOx/NtZdUq3Js9fvm7LsPyyv1nxEyMfTz4V4uPdyOx4vgs/WstKheW+cvtOcaHx8S+3uT+5a4n7
YhlGXXlO+dTrtbaPnWLW4tezceNSZAWehTd+PuH5eGY8/4Pe7NQp16o8Pzq373D2u3OIh3GO5xBi90bchRPXH1r7itc07s9fuOvu
Gd299qkd+PKuuwqde9y6WnzXXSCu79/cdZeV85TO+3N9/2auMfrs+HxvrtG1H6k6tbhji8yJ3r9xTvSmc6L51dbP74nTUAqdgXYc
HU5278syx6YTc2NbM8eGW7gNNH1YOtnd/oPzpbgaaJrhcT5kzbHGWzTQlOHyZLf51H5sPoCN6cm22gX+ervEj3++hye7/hZ8LvHP
2w77J7s1FRyU+PFbo32y2Rd/v34v8+/vvesnu7nkbLzL/P29g3GyO4b4vl6ZH8+vFfz7DJXzpMJfX79y4vte/P185jDQKoMnf927
cy5U+esV/Yt/3tbjn5et8u9fA38deHvf/EqnlV+8P83clh+fy/Djb4LZcMaPv2ZuEfeMAedtphxxf9nl399XPsc3DzxeuqJ8judv
5cePlM/x7Z7o70HrTLTOi39//Rry768LhvawxZO/39BWE62r8/az/YW/3hC8Fv0xaifOa8HQv9qLt1/vaTf++v7Nx0PfcD4Irghm
ryX/fhVeF/Fh2SlnQ/BGxM96jfjxDHiQ4ePxYGL8xedvRLyNSY8f/wAW49EYtPjrd9He55CPV6PX4K+fBPfFeDYXdf55VXj90Bff
z/NJy8LrBz7+WlWwIXgr8qG/Mb9lPkloXZTbdO7a/dltzEWLmXU4G+0K51597Nqt8nPc1YPy4qLMc7Zrt02fv14uFS9Kcdp1bXMW
jLumVeKv1+qc+Sjz49dF/vqq3nTt3lnwoni9KHXBpvvmXC/y48ue5dqNULBZ5N/n5Tj3fMFagb9/INi8hbx9ywI/vpLTXLvLOOvT
PH/9LNjMq/z79Tx//8bj3Dlz1os5fnxTcN3P8tcn2WvE3VDwTuXvz9Qqrl2b5Xh/mip/f3ji3A8Fm+Ei4pqf55+XeV8j7p4FF1/F
iE23wD+v9mpFn9coc9aMgB8/qvPva98Ea0Eram/nzFl/+vz195RzbyXe3/P5642p6D983low9JcxzsbDX0THs454fRtwvorvM/hF
sGs4L85fk4JrW6uiGM+Qv39fU/nrI86mm+XcFaz74vu7Ij7wumXmxecV+Ou7LH9/I8/jo/M1wEUZi8/vzUT8q+VP/Bqdt4hnZRH1
p+WK8e1WP+3v73g+GJPqZ7z7M5Evu8wnP7rnp+ifyDd3yvPJKj9E/ij8+IPIt5p/55/3pbX4/Ds3F/ET+ehoi7uiTdf888pf/PiR
4J3HuWVy5v5xVgXXboJPgpU6Z1PhrF8EX+uO6M9VjLf4/GqOc8fnrJ1j7p4Fhwof363H2erw92uBaF9LcLshuJHhr8P3N8830Z4M
789EtI+tOOs90X9obzMv+lMU8cmK/vRDzsZMsCPY6PD+a/mYTZOzfhSse5ybgrWD4Ls3Fvkv4hVUipGfRkP42a5co3j2BBtBmb++
yPF4M1/Ef1rm7z95fDxYPhD5IfyE8eqCb1+Fa+RP/yzGW8/Hvsy4T1o998nvjsgP8xr70itzXzRb5BvkYzvP80nrvD/5qYcif5vC
F+Aa+w7/4NrsVOle5WdvUdy5vI3uwvus/49459anJjFP7jngXXjn5PEO3IXXTt6Fd/32LrzE/Cc08sk96Zbb9Rrnu1cX/xzmu9ZB
8zrn7KdW8Zmb0FpFNJdpKPFP9kdzmZNm5Zt13Rb3lY15P+Z1/qe1uBvFDdaa1qw0eFsHgo8O51ZT8FjwyRY8FzwTvNQ4m05D3OYi
OBvMNa29Fp9X1x0+VRJPaPXHNX68Kb5vHPDvM5qczZcITiCC2azwiZS+FdyxORsqZ7Ms7qh8O/wk13JM/vpZcE/cHcsvZHBHjbh7
JhA3ynQFG8BwfMXguBM31vQDcffN0YA7bDjnxFyvPRdj4Ymvvjof1rOCN+L1hrj7WzcF2+J1q6nDbqYt7gEUc76K4D4w1IZUwT1g
mEsGOtzBk2B+7ec/eZE7bVU034nv7YGnI/QafL/4/DbkylVwDj4/EO2vivavRH/q0D9HsGpz7lmczUHMmmXCzUY8HqrYcu1pcTzO
DudWgbN+h88Tr9eDmCFe5l18XxviJea4PUe0LwftE2xBew3Blva9eBT0H82Le9qD3NNQva+Mufr71Qrnt+SdWCd84ofcJRzdcerV
3/N1m5+RyL0Ap21jkmu549+xJvid+uQP7xJOnA9y5HwA97C03Dltl/6L7WrqUzu1lvmn7fonddNe8CD3UJzEnnH+dxwzfm48vfGQ
tmmbqrhhLiPMYV7TzpmlbTmzzpRrjQITxpiVFxddCZX1iCnzS8PMjOqGrXRt584qSr4bKrm2GSjH197ia+XmyFRYNdtVqof9mhW7
84V4f128fxOK9+/MattsNpW6PayzzK58GFXLtWZBGTrvIcs1bc9UzpniUdm+hlumXroXt3qw2g7/vsNd3HF7F+/vwPtz4v1P8f5O
QYH280t06OLdyS17qbOB6F95dsmL/vFrwbF4OIr+ldaZ19AIRP8Cs3Durp3MfG/O2bXsF8PyfbxzMseXA/0xTaXGz0a8Pw70pyX6
Y0A8oD9M3CFsabx9+66Ixzjk7a05Ih5H0Z+tyePTCBT4fv7+vclfbzqif33Rv6NbWeituVJUngvR/rPL+9eG/nmif1+if22Iz5u9
jtbD5fEpQ3wy4v2BiE/X4e/3W3H/e6I97lpwXnBf4+1xj+L9RfH+jHj/6Cm4Kr6fzRXesIJob0bEX4HXM+w9rmtjfl51etxruy5S
1rB40mhXjY9/l19jLfMo8kjXhk4wtE2rWbO0k74//cB/pyX9F+47v/9+wPw9/jKz2XJwxDvO+6XMPCxX8so6g4kRHmthpbsYz6PX
e+o0VNoZTUWudZ1iWLz3X108vnNpdtxM/3m28fWmOp2MKiXmVTDR+oxtw0pGLXSrwMbWX7uZcDUb4/Hds7cJK+OOq+HrOjt0eA5t
Kpfo/UvNGimjzMvC7+tursXQ73fe0fcxdzkclba16Rxf7687JTO8qE70em95dMKC4cya+Lrm2Bm3VFLP3ag/rN90Sx3fiPrHRt3F
KDPsvCvR57VK87A6uwyiO/T1OXeitDsOotdb/drMzBTbowq+bprX/ihTWB6j72s4z5qrKLVc1P6+uWy6mbHVtaP+9KunsJxbNqPP
0zaZclgu5ypH5PrXY+wqlyAXjU9THw/DzK04ieLfLIxrZunJ9ADj129e12G5Xs6vo/g64TksHjJK9H3t7Svg8eqDc6I/9VbXVcJr
JYpfPRzYZqU49KL4GOtx2c0614OKn2+2MpNRdTA3o/zgS+BsWJgPeyq+36yoRliqlu5Re/ScuTZzjY3nKN/lXmPRMEvN8laL8mnT
1sPStFi+RPHQ60++tFsXnSh+vYkVKldVLeD7669ZeZRbfjn3qL/3QRiW8plPPHuD8jCs9M/1KN+bS1szlWvFivrXek+vbumwfUX5
2K/mzVG+1nl+2uM9mVt53K/jaLzGu7dbsp/T6PtrxfHBzGUGw+j9prcYhdX1MozGr6/7oVva7fQo3s1FZz8qTl/bMcanN3H4OV8Z
7aN81cat7ijjVGYfPzcDPVQOy2rUnn6QfYbFzPYUxb+eGY7C4mM3j77PqN46Ls8g8xK1ZzPZuYX25hW93rUV3yy3s2bU3nbl+A5L
X+o6yqea0TRGSk4Za+ifObdzbuHWnUTjX1OvD7d8M/JRPJpbezjKVO+NKD+72cZlVLoZyhqP1zxnPqrU8lrUv/rY0/j4Gtno+9rv
U22UybzPUX/ZddUeZVbOLGpvs9Fuhkow1SK/Gl+27lbvsyDKn+Z167qq095Hx3fsmelWbpYWjU+X9V9hOdupRdxvTN1RuaiWonyq
5UfmqNrMfs53rVshdAvayp9j/3sPZRcq/a9mEPVvq3VH1fqjF/WfdUpXNz98rqPXG1X/ypcKlWXkQ1fJFUblmnMtROOz3K9MZcRX
GNF47m+ZUX5sn6Px6jw7qpkbFL2oPbWxxs+vwXr8OZ+F58AsNh09Or63tnpm9dj0bIx3p2CWzJKiDD/nN225cdXD0oza08pbE7N6
CiZR/PqzXG1UWWSmUfx774ZlVmzlk19arT8MSzf/HJ3/OgtrFVb8Spz/a9ccZeyvc5RP1rS7CasZ1Yw+rzU88Wv8mUczis9jPhqV
Zlbuc72oeBNXsUruHNtfX+UqZn48a0bnS8O9tkbKyehHPuvaYxKWjq9VNN7WXuu5yvR4bOL72637zSx6rXc0Pr2513XLzfv+cz4c
rvxRth5eP+OTYpj/qrf+oEfuXZ0kf4ODe1p9e+2+GHbO9vqJNXv3N67Zu7+0ZjdhnhRET16R3xzwaUsD2nLvyfuuP/dXz8vfzpEr
N6bRJ2hfq3aosnmumlvMxP2R8t7glpvdiN9cQd77wzVO+gnNZJwKg2/ahvdme+yQ3mNJ76HM/UQsXU3Ecvz9ey4/x/8olt1ovfHd
9Y5i5X94n7XH3v/N7fzhuuyhkXtdvFW9ut8YC+3fvn79Tt7B2KqWLcd2wf9bVBdezV0M+RSet6m1v5ajHHVah2I1lYuJNnYN0Ub7
n7Txt+cfuKE25Ro7t3mv8pOgxc+e6bVs5z2vTLOqV5v8yr23nShwVb+7XrUDeZ+P2B+EJxL/S7W0339fcEDqH8tZL7s5LKyfYaww
n8b97zw/4g2Gf1Rd9FGvnf/p8yDe4LfWbL89F/xX29awvv8Mizf4ec5XTdJGPp7iScCsv+Dn/qHx07SxZc2+//xR63j8CWpxj7Z5
/vZ5ntbx8vvWCuzlZDAsKVvVfvj5auCWC+akOMy8dmvHf5dKffP757phUP3ec1fe8L85B/Ufx69bk+P7nk/5/G7WI8/PLbp/3PVT
HZDnrFzeptPqjM+KjIb/7vOKHtiT78arT+YY4onwgMeo//NcIyrse8+mtY6V31af/s419Rfr0z9wYKw9Us/4LeyfJl5Za/xPnjf0
xjTPBtpvy7P4+CjPeJyavXzveWztAk+x/PYl64fvr96qUnvdmDnobdaDbnneWlUXOWOq5Ny3/+qvg2eF+dl5LnOoTnv+/e4e1EnJ
6w2s03hWtXV9rVlWprwyreliagdVv7O8larv3Fdm4WUWQfgO5qpddbWc0i4EPT88aye1PXXzL+vr1eqxojUcjTJazXjVZs/DadBo
Fg9jPWs3r9+fL2abjNZk4/XQ6QdzxvdjpJ0nudap9/usl7I2OScsruvc6bCcvmAeNPl5rpkTfba5LhqDS+s0/g3eGY638Ios+yPv
xPmyFfizSyZch10G56fspp2dt+lzy2ueweLZQ/FbQiZBz53lm94km121s465zlb5WDgDzXgstFxxtzYWC8tu3qZO7znLz73pURto
h1NLfO7P+VsK/uf/+Mdqedxu/pt+3UDHMoZ3y8iLz+LH1Xv+RixZHJuH8F4z6S93mH5eG4vX6nqdh8WrePr5ftODPfx6geiRzkY7
cBrLehV+RQA/tTXbwdFa1Gsqf63VDi6jrqu9e0M16L3VV/etvfrmJeiPLmpvOG+3g3t9Pmup8EuBnPvN1PafXz8gPqvbDtTmOlf1
No3NXkzBzeG9b1l73jY+/fWODv/sZ29YyPVGtmce7kz3WqLdx/V7zvilry6m1P6npMJ/pifLYdWma5SVUbhsKu2XNqCPuvLLDD/n
Z3kbjp5lbGvRrxoIm9EvC/3mMfqJdm/W4sfTd98rr8xy819xzGI3n76CZd1qR9/5jn7JK47H8JtfVSA+R/xy1qdIu46hw69/+PuX
nf4pftlph7clj48X8ZjWLXHqXlSOweaTr3z+MWwGT8VqZrOUG6/rjXKntHEos3AwpTy61zqUZ8eiTnn1uOco7zznTtndjfeUz/Pm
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
yf4gMNkfBCb7g8BkfxCY7A8Ck/1BYLI/CEz2B2NmhMn+IDDZHwQm+4Nxe1iqvSzVH8pkfxDjIfcHMV5yfxCY7A/G8aZM9gfj8aJM
9gdxvOX+IOaD3B+M84Wl8oml8o0y2R/EfJX7g5jPcn8wznfKZH8w5ii/HKP2pn4AEz+AiR/AxA9g4gcw8QOY+AFM/AAmfgATP4CJ
H8DED2DiBzDxA5j4AUz8ACZ+ABM/gIkfwMQPYOIHMPEDmPgBTPyImREmfgATP4CJH3F7WKq9LNUfysQPjIf0A+Ml/QAmfsTxpkz8
iMeLMvEDx1v6gfkg/YjzhaXyiaXyjTLxA/NV+oH5LP2I850y8SPmT/1nke1XaP1KMK1fCab1K8G0fiWY1q8E0/qVYFq/EkzrV4Jp
/UowrV8JpvUrwbR+JZjWrwTT+pVgWr8STOtXgmn9SjCtXwmm9SvBtH4lmNavBNP6lWBavxJM61cfZoRp/UowrV8JpvWrT3tYqr0s
1R/KtH4F8SD1K4gXqV8JpvWrT7wp0/rVZ7wo0/oVjDepX0E+kPrVJ19YKp9YKt8o0/oV5CupX0E+k/rVJ98p0/rVh0V+ua43uj7t
2I8Pf/z48MePD3/8+PDHjw9//Pjwx48Pf/z48MePD3/8+PDHjw9//Pjwx48Pf/z48MePD3/8+PDHjw9//Pjwx48Pf/z48MePD3/8
+PDHjw9//KDMCH/8+PDHjw9//KDtYan2slR/KH/8iOMR+RHHK/Ljwx8/aLwpf/yg40X540c83pEfcT5EftB8Yal8Yql8o/zxI87X
yI84nyM/aL5T/vhBmedXkA2vh0cz+MyvYo78iDnyI+bIj5gjP2KO/Ig58iPmyI+YIz9ijvyIOfIj5siPmCM/Yo78iDnyI+bIj5gj
P2KO/Ig58iPmyI+YIz9ijvyIOfIj5siPBDPCkR8xR37EHPmRaA9LtZel+kM58kPGA/2Q8UI/Yo78SMSbcuRHYrwoR37I8UY/ZD6g
H4l8Yal8Yql8oxz5IfMV/ZD5jH4k8p1y5EeC/cBwDuZ90nxqkR+S0Q/J6Idk9EMy+iEZ/ZCMfkhGPySjH5LRD8noh2T0QzL6IRn9
kIx+SEY/JKMfktEPyeiHZPRDMvohGf2QjH5IRj+SzAijH5LRD8noR7I9LNVeluoPZfSDxAP8IPECPySjH8l4U0Y/kuNFGf0g4w1+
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
xBxdPxLMCEfXj5ij60fM0fUj0R6Wai9L9YdydP2Q8cDrh4wXXj9ijq4fiXhTjq4fifGiHF0/5Hjj9UPmA14/EvnCUvnEUvlGObp+
yHzF64fMZ7x+JPKdcnT9SLCval3FzL301xj9IAx+EAY/CIMfhMEPwuAHYfCDMPhBGPwgDH4QBj8Igx+EwY+jZPCDMPhBGPwgDH4Q
Bj8Igx+EwQ/C4Adh8GMsGfwgDH5YSWaEwQ9yPPhBGPxItYel2stS/aEMftB4CD9ovIQfhMGPYzLelMGP1HhRBj/oeAs/aD4IP1L5
wlL5xFL5Rhn8oPkq/KD5LPxI5Ttl8CPFflUvmWFhvN8X0A/C4Adh8IMw+EEY/CAMfhAGPwiDH4TBD8LgB2HwgzD4QRj8eEgGPwiD
H4TBD8LgB2HwgzD4QRj8IAx+EAY/NpLBD8LgRy/JjDD4QY4HPwiDH6n2sFR7Wao/lMEPGg/hB42X8IMw+PFIxpsy+JEaL8rgBx1v
4QfNB+FHKl9YKp9YKt8ogx80X4UfNJ+FH6l8pwx+pNgvOHrTLTcL7zX6QRjru5KxvisZ67uSsb4rGeu7krG+Kxnru5KxvisZ67uS
sb4rGeu7krG+Kxnru5KxvisZ67uSsb4rGeu7krG+Kxnru5KxvisZ67uSsb4rGeu7SWaEsb4rGeu7krG+m2wPS7WXpfpDGeu7JB5Q
3yXxgvquZKzvJuNNGeu7yfGijPVdMt5Q3yX5APXdZL6wVD6xVL5RxvouyVeo75J8hvpuMt8pY303yX7+MO2Nyk7DjdbnhLG+Kxnr
u5KxvisZ67uSsb4rGeu7krG+Kxnru5KxvisZ67uSsb4rGeu7krG+Kxnru5KxvisZ67uSsb4rGeu7krG+Kxnru5KxvisZ67uSsb6b
ZEYY67uSsb4rGeu7yfawVHtZqj+Usb5L4gH1XRIvqO9KxvpuMt6Usb6bHC/KWN8l4w31XZIPUN9N5gtL5RNL5RtlrO+SfIX6Lsln
qO8m850y1neT7Be17NAt5nqjC/pBGPwgDH4QBj8Igx+EwQ/C4Adh8IMw+EEY/CAMfhAGPwiDH1fJ4Adh8IMw+EEY/CAMfhAGPwiD
H4TBD8Lgx0Iy+EEY/GglmREGP8jx4Adh8CPVHpZqL0v1hzL4QeMh/KDxEn4QBj+uyXhTBj9S40UZ/KDjLfyg+SD8SOULS+UTS+Ub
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
YfDDTDIjDH6Q48EPwuBHqj0s1V6W6g9l8IPGQ/hB4yX8IAx+uMl4UwY/UuNFGfyg4y38oPkg/EjlC0vlE0vlG2Xwg+ar8IPms/Aj
le+UwY8U+29RCCj1/Ut0fzth3B+UjPuDknF/UDLuD0rG/UHJuD8oGfcHJeP+oGTcH5SM+4OScX9QMu4PSsb9Qcm4PygZ9wcl4/6g
ZNwflIz7g5Jxf1Ay7g9Kxv1Bybg/KBn3B5PMCOP+oGTcH5SM+4PJ9rBUe1mqP5Rxf5DEA/YHSbxgf1Ay7g8m400Z9weT40UZ9wfJ
eMP+IMkH2B9M5gtL5RNL5Rtl3B8k+Qr7gySfYX8wme+UcX8wyX5h2dFHmXWwiNYfhLF+JRnrV5KxfiUZ61eSsX4lGetXkrF+JRnr
V5KxfiUZ61eSsX4lGetXkrF+JRnrV5KxfiUZ61eSsX4lGetXkrF+JRnrV5KxfiUZ61eSsX6VZEYY61eSsX4lGetXyfawVHtZqj+U
sX5F4gH1KxIvqF9JxvpVMt6UsX6VHC/KWL8i4w31K5IPUL9K5gtL5RNL5RtlrF+RfIX6FclnqF8l850y1q+S7CuXimlmrq9WtP4g
jM+fS8bnzyXj8+eS8flzyfj8uWR8/lwyPn8uGZ8/l4zPn0vG588l4/PnkvH5c8n4/LlkfP5cMj5/LhmfP5eMz59LxufPJePz55Lx
+XPJ+Py5ZHz+XDI+f55kRhifP5eMz59LxufPk+1hqfayVH8o4/PnJB7w/DmJFzx/LhmfP0/GmzI+f54cL8r4/DkZb3j+nOQDPH+e
zBeWyieWyjfK+Pw5yVd4/pzkMzx/nsx3yvj8eZL9vPm03Ez+VYzWH4SxvisZ67uSsb4rGeu7krG+Kxnru5KxvisZ67uSsb4rGeu7
krG+Kxnru5KxvisZ67uSsb4rGeu7krG+Kxnru5KxvisZ67uSsb4rGeu7krG+m2RGGOu7krG+Kxnru8n2sFR7Wao/lLG+S+IB9V0S
L6jvSsb6bjLelLG+mxwvyljfJeMN9V2SD1DfTeYLS+UTS+UbZazvknyF+i7JZ6jvJvOdMtZ3k+xnlrv6SKm9r9H6gzD4QRj8IAx+
EAY/CIMfhMEPwuAHYfCDMPhBGPwgDH4QBj+eksEPwuAHYfCDMPhBGPwgDH4QBj8Igx+EwY+tZPCDMPjRTzIjDH6Q48EPwuBHqj0s
1V6W6g9l8IPGQ/hB4yX8IAx+PJPxpgx+pMaLMvhBx1v4QfNB+JHKF5bKJ5bKN8rgB81X4QfNZ+FHKt8pgx8p9rPXQdNURuEyWn8Q
Bj8Igx+EwQ/C4Adh8IMw+EEY/CAMfhAGPwiDH4TBD8Lgx0ky+EEY/CAMfhAGPwiDH4TBD8LgB2HwgzD4MZEMfhAGP2pJZoTBD3I8
+EEY/Ei1h6Xay1L9oQx+0HgIP2i8hB+EwY9TMt6UwY/UeFEGP+h4Cz9oPgg/UvnCUvnEUvlGGfyg+Sr8oPks/EjlO2Xwg37fJLuZ
Zu9e7TCftfaOVx/Ol+23s5jlauqm0brOT1V3lV+c1l7tvJhU95vG4L2ctnaLw/zS2r/Ku0l21TpoA20437cOTa/JP6upW3rrYHkt
Y36y9YuuxT/6pnWYJI5v7ZuabszPtn5+v7Sj9vfP3z8/649jVjStqSmf/0eh5P/0/v8HxeNX9f/7/Nf5+a/1/y8Zj3+h/3/H4z/F
l3/Vn7+vL/9Z8fgX/Pk7Hn/tePyr59e/4/GXjce/er39S8Tj7/nH75sPf8fjLxiP36f/f5352O8Yj7/X9/8GP/7o/Ps54vHz+PgH
ni9+tvPTH3K++DnP13+IHz/l+fqPGZ+f8vr1p/Tj3zO/+1P68XvH44+eb/5E8fijff0p5v8/0frjj47Hz3P+/qPXhz/b/OaPicfP
ux79vePx38M/e73xv4X/RPXXP2U+/Nni8Seuv/7Z67n/6fnw815P/mr1+b9GPfs/vf9/XDz+M/d//97v+8+6/+zvn79//v75+X6+
/4zScfeLzyidqvtVQ7/Mh/Pr388q/f3zH/PT1cv+KO/Ve+uMYbEjOze9w6jgBMVx9T+i/z3j1HaL45x7V57nR+abuc2rttqaynZu
/5XnNmbbH3aV9WiR+XVzPSWXNRzOL5P9haLQOZZqzPmvzH0z/UZtrWwMayXe/+f/0cfNlpb5F9YC/XpDUzqtwfGvEQ8j3xg2lcWr
9mC5ymBgKro1uCvBdrH/lflxmeePSql7ff414vH9n4b1nLDLqDT45XiY15r6n7FW7HyVuuEvxmNeat4zf/VQTOv9M1t3d5vRP4lH
peGO3colkxtnpvp5wGyz7ob3v2Q8Xhf7n54/tn42w3Lndt+sVIbBUTHY02ZPbdQ21b9YJIzgnr9Ud89H8M/i8dwUq6zy6C/CjHk2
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
"""

def _unblob(s):
    return json.loads(zlib.decompress(base64.b64decode("".join(s.split()))).decode())

FAILED = []

def _fail(what, err):
    FAILED.append("%s: %s" % (what, err))

def _ensure(spec):
    path, ntype = spec["path"], spec["type"]
    node = hou.node(path)
    if node is None:
        parent_path, name = path.rsplit("/", 1)
        parent = hou.node(parent_path or "/")
        if parent is None:
            _fail(path, "父网络不存在")
            return None
        node = parent.createNode(ntype, name)
        if node.name() != name:
            node.setName(name, unique_name=False)
    elif node.type().name() != ntype:
        _fail(path, "已有同名节点但类型是 %s" % node.type().name())
    return node

def _clear_auto_children(node, keep):
    # VOP subnet / matnet 新建时会自带子节点，hip 里没有的删掉
    for c in node.children():
        if c.name() not in keep:
            c.destroy()

def _add_spare(node, ds_blocks):
    group = node.parmTemplateGroup()
    tmp = hou.ParmTemplateGroup()
    tmp.setToDialogScript("{\n    name spare\n" + ds_blocks + "\n}\n")
    added = False
    for t in tmp.entries():
        if group.find(t.name()) is None:
            group.append(t)
            added = True
    if added:
        node.setParmTemplateGroup(group)

def _conv_set(parm, v):
    tmpl = parm.parmTemplate()
    tt = tmpl.type()
    T = hou.parmTemplateType
    if tt == T.String:
        parm.set(v)
    elif tt == T.Toggle:
        parm.set(1 if v in ("on", "1") else 0)
    elif tt in (T.Int, T.Float, T.Ramp, T.Folder, T.FolderSet, T.Menu):
        try:
            f = float(v)
            parm.set(int(f) if tt != T.Float else f)
        except ValueError:
            try:
                parm.set(v)                                   # 菜单按 token 设置
            except Exception:
                items = list(getattr(tmpl, "menuItems", lambda: [])())
                parm.set(items.index(v))
    else:
        parm.set(v)

def _set_parms(node, pairs, final=True):
    """返回没设上的 (name, vals)。多参数块的实例参数要等计数参数设好才出现，所以外面会重试。"""
    left = []
    for name, vals in pairs:
        pt = node.parmTuple(name)
        if pt is None:
            p = node.parm(name)
            if p is None:
                left.append((name, vals))
                if final:
                    _fail("%s/%s" % (node.path(), name), "参数不存在")
                continue
            pt = (p,)
        for i, v in enumerate(vals):
            if v is None or i >= len(pt):
                continue
            try:
                _conv_set(pt[i], v)
            except Exception as e:
                if final:
                    _fail("%s/%s[%d]" % (node.path(), name, i), e)
                else:
                    left.append((name, vals))
                    break
    return left

def _set_exprs(node, exprs):
    for chan, expr, lang in exprs:
        p = node.parm(chan)
        if p is None:
            _fail("%s/%s" % (node.path(), chan), "表达式参数不存在")
            continue
        try:
            p.setExpression(expr, hou.exprLanguage.Python if lang == "python" else hou.exprLanguage.Hscript)
        except Exception as e:
            _fail("%s/%s" % (node.path(), chan), e)

def build(out_path=None):
    hou.setFps(24)
    hou.playbar.setFrameRange(1, 240)
    hou.playbar.setPlaybackRange(1, 240)
    spare = _unblob(SPARE_BLOB)
    big = _unblob(BIG_BLOB)
    children = {}
    for s in NODES:
        parent, name = s["path"].rsplit("/", 1)
        children.setdefault(parent, set()).add(name)

    nodes = {}
    for s in NODES:                         # 1. 建节点（父网络在前）
        try:
            n = _ensure(s)
        except Exception as e:
            _fail(s["path"], e)
            n = None
        if n is None:
            continue
        nodes[s["path"]] = n
        if s["type"] in ("subnet", "matnet") and s["path"] in children:
            _clear_auto_children(n, children[s["path"]])
        try:
            n.setPosition(hou.Vector2(*s["pos"]))
            if "color" in s:
                n.setColor(hou.Color(s["color"]))
        except Exception as e:
            _fail(s["path"] + " 位置/颜色", e)

    for s in NODES:                         # 2. 额外参数界面
        n = nodes.get(s["path"])
        if n is not None and s["path"] in spare:
            try:
                _add_spare(n, spare[s["path"]])
            except Exception as e:
                _fail(s["path"] + " 额外参数", e)

    for s in NODES:                         # 3. 参数值与表达式
        n = nodes.get(s["path"])
        if n is None:
            continue
        todo = s.get("stored", []) + s.get("parms", []) + list(big.get(s["path"], {}).items())
        for _ in range(3):
            todo = _set_parms(n, todo, final=False)
            if not todo:
                break
        _set_parms(n, todo, final=True)
        _set_exprs(n, s.get("exprs", []))

    for s in NODES:                         # 4. 连线
        n = nodes.get(s["path"])
        if n is None:
            continue
        parent = s["path"].rsplit("/", 1)[0]
        for idx, src, out_idx in s.get("inputs", []):
            src_node = nodes.get(parent + "/" + src) or hou.node(parent + "/" + src)
            if src_node is None:
                _fail("%s 输入 %d" % (s["path"], idx), "找不到 %s" % src)
                continue
            try:
                n.setInput(idx, src_node, out_idx)
            except Exception as e:
                _fail("%s 输入 %d" % (s["path"], idx), e)

    for s in NODES:                         # 5. 标记
        n = nodes.get(s["path"])
        for f in s.get("flags", []):
            try:
                {"display": n.setDisplayFlag, "render": n.setRenderFlag,
                 "bypass": n.bypass, "material": n.setMaterialFlag}[f](True)
            except Exception as e:
                _fail("%s 标记 %s" % (s["path"], f), e)

    if out_path:
        hou.hipFile.save(out_path)
    print("建了 %d 个节点，失败 %d 处" % (len(nodes), len(FAILED)))
    for f in FAILED:
        print("  失败：", f)

if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
