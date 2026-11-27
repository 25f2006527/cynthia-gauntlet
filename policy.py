_A='#$%&()*+-./0123456789<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[]^_`abcdefghijklmnopqrstuvwxyz{|}~'
_B=len(_A)
_AI={c:i for i,c in enumerate(_A)}
_T=('normal', 'fire', 'water', 'electric', 'grass', 'ice', 'fighting', 'poison', 'ground', 'flying', 'psychic', 'bug', 'rock', 'ghost', 'dragon', 'dark', 'steel')
_TI={t:i for i,t in enumerate(_T)}
_AC=(30, 50, 70, 75, 80, 85, 90, 95, 100, 101)
_AN=len(_AC)
_TCB='2222222222221022121124422222412124241212224222421222241122204222212221421221412142121211241224422224214222242121114024422224221122211220242412242021422242221424222241222122222244221222201212242112142212412422241214242222102222222224224211222222222222224212222221222422421121112422222242221'
_TM={'0':0.0,'1':0.5,'2':1.0,'4':2.0}
_TC=[[_TM[_TCB[i*17+j]] for j in range(17)] for i in range(17)]
_SP={}
for _e in 'abomasnow:$v$@$-$@$7#x;abra:$2#O#J$M#s$>;absol:$]$g#x$-#x$-;aerodactyl:$l$M#}#x$-$g;aggron:$b$R%A#x#x#n;aipom:$R$&#s#d#s$7;alakazam:$R#n#i$l$7$];altaria:$g$&$>$&$M$2;ambipom:$g$H#~#x#~$W;ampharos:$v$-$-$W$>#s;anorith:$H$C#n#d#n$-;arbok:$W$7$%#}$1$2;arcanine:$v$R$2$H$2$C;arceus:%<$]$]$]$]$];ariados:$b$>$&#x#x#d;armaldo:$g$b$H$&$2#i;aron:$M$&$H#d#d#Y;articuno:$v$7$H$C$b$7;azelf:$g$b$&$b$&$W;azumarill:%$#n$2#n$2#n;azurill:$M#O#d#O#d#O;bagon:$H$-#x#d#Y#n;baltoy:$C#d#s#d$&#s;banette:$[$W#}$5#{#};barboach:$M#l#g#j#e#x;bastiodon:$W#p%3#k$o#Y;bayleef:$W#z$2#{$2#x;beautifly:$W$&#n$>#n#};beedrill:$]$2#d#i$2$-;beldum:$C#s$2#_#x#Y;bellossom:$g$2$7$>$H#n;bellsprout:$M$-#_$&#Y#d;bibarel:$k$7#x#s#x$(;bidoof:$V#i#d#_#d#Z;blastoise:$k$5$H$7$M$0;blaziken:$l$]$&$R$&$2;blissey:&m#E#E$-$l#s;bonsly:$M$2$C#E#i#E;breloom:$W$g$2#x#x$&;bronzong:$_$=$X$1$X#];bronzor:$T#S$8#S$8#R;budew:$C#Y#_#n$&#s;buizel:$R#}#_#x#Y$7;bulbasaur:$H#m#m#}#}#i;buneary:$R#~#h#h#t$7;burmy:$C#X#i#X#i#`;butterfree:$W#i#n$2$2$&;cacnea:$M$7#d$7#d#_;cacturne:$b$W#x$W#x#s;camerupt:$b$H$&$M$-#d;carnivine:$f$H$)$>$)#j;carvanha:$H$>#O#}#O#};cascoon:$M#_#s#T#T#J;castform:$b$&$&$&$&$&;caterpie:$H#Y#_#O#O#i;celebi:%$$H$H$H$H$H;chansey:&h#@#@#_$M#n;charizard:$j$6$0$Q$7$H;charmander:$B#p#g#x#n#};charmeleon:$U#|#v$2#}$2;chatot:$h#}#i$@#f$?;cherrim:$b#x$&$9$0$7;cherubi:$H#_#i#z#q#_;chikorita:$H#m#}#m#}#i;chimchar:$G#v#h#v#h#y;chimecho:$]#n$&$C$2#};chinchou:$g#b#b#t#t$#;chingling:$H#Y#n#}#n#i;clamperl:$>#|$7$+#s#[;claydol:$W$&$M$&$]$-;clefable:${$&$*$7$>#x;clefairy:$b#i#l#x#}#_;cleffa:$M#T#W#i#s#J;cloyster:$M$C%A$7#i$&;combee:$7#Y#f#Y#f$&;combusken:$W$7#x$7#x#s;corphish:$F$2#}#n#_#_;corsola:$R#s$7#}$7#_;cradily:$r$3$E$3$O#g;cranidos:$_$b#d#Y#Y#v;crawdaunt:$Z$]$7$>#s#s;cresselia:%<$&$]$-$g$7;croagunk:$K#y#d#y#d#n;crobat:$q$>$2$&$2$g;croconaw:$]$2$2#w#{#v;cubone:$M#n$C#d#n#_;cyndaquil:$B#p#g#x#n#};darkrai:$b$>$>$l$>$b;delcatty:$b#}#}#s#s$&;delibird:$H#s#i#}#i$-;deoxys-attack:$M%A#O%A#O${;deoxys-defense:$M$&%*$&%*$>;deoxys-normal:$M${#n${#n${;deoxys-speed:$M$C$>$C$>%A;dewgong:$v$&$2$&$C$&;dialga:%$$]$]${$H$>;diglett:#}#s#T#_#i$C;ditto:$K#l#l#l#l#l;dodrio:$W$R$&#x#x$H;doduo:$>$7#i#_#_$-;donphan:$v$]$]#x#x#n;dragonair:$X$6#}$&$&$&;dragonite:$w$k$C$H$H$2;drapion:$b$>$R#x$-$C;dratini:$D#|#i#n#n#n;drifblim:%Z$2#h$>#r$2;drifloon:$v#n#^#x#h$&;drowzee:$W#l#i#g$>#f;dugtrio:$>$2#n#n$&$];dunsparce:%$$&$&#}#}#i;dusclops:$C$&$g#x$g#T;dusknoir:$H$H$l#}$l#i;duskull:$-#d$>#Y$>#T;dustox:$W#n$&#n$>#};eevee:$R#s#n#i#}#s;ekans:$>#x#h#d#r#s;electabuzz:$]$5#u$C$7$M;electivire:$g$`$#$C$7$C;electrike:$C#i#d#}#d#};electrode:$W#n$&$2$2$q;elekid:$H#{#a#}#s$C;empoleon:$p$8$<$S$I#x;entei:%5$W$7$>$-$H;espeon:$]#}#x$g$C$R;exeggcute:$W#d$2#x#i#d;exeggutor:${$C$7$b#}#s;exploud:%)$?#{$?#{$$;farfetchd:$O#}#s#v#z#x;fearow:$]$>#}#y#y$H;feebas:$-#J#O#E#s$2;feraligatr:$q$M$H$1$5$0;finneon:$L#m#t#m#y#~;flaaffy:$b#s#s$2#x#i;flareon:$]$g#x$C$R#};floatzel:$q$M#s$7#n$W;flygon:$l$H$2$2$2$H;forretress:$g$>$q#x#x#d;froslass:$b$2$&$2$&$R;furret:$q$.#|#i#s$>;gabite:$`$>#}#n#s$4;gallade:$`$b#}#}$W$2;garchomp:%.$g$C$2$7$J;gardevoir:$`#}#}$b$W$2;gastly:$7#_#Y$H#_$2;gastrodon:%1$5$$$@$4#c;gengar:$W#}#x$g$-$R;geodude:$C$2$H#Y#Y#O;gible:$U$&#i#d#i#f;girafarig:$b$2#}$>#}$7;giratina-altered:%Z$H$]$H$]$>;giratina-origin:%Z$]$H$]$H$>;glaceon:$]#x$R$g$C#};glalie:$l$2$2$2$2$2;glameow:$L#s#f#f#a$7;gligar:$]$-$M#_#}$7;gliscor:$g$C$b#i$-$C;gloom:$W#}$&$7$-#d;golbat:$g$2$&#}$-$>;goldeen:$H$##x#_#n#{;golduck:$l$4$0$C$2$7;golem:$l$R$g#s#}#i;gorebyss:$R$6$M$V$-#p;granbull:$v$]$-#x#x#i;graveler:$R$C$W#i#i#_;grimer:$l$2#n#d#n#T;grotle:$g$=$7#s#}#`;groudon:%$${$q$H$>$>;grovyle:$M#}#i$7#}$C;growlithe:$R$&#i$&#n#x;grumpig:$l#i#}$>$R$2;gulpin:$b#g#q#g#q#d;gyarados:${$b$1#x$H$3;happiny:%$#@#@#J#}#Y;hariyama:%T$]#x#d#x#n;haunter:$H#n#i$W#s$C;heatran:$w$>$N$g$N$/;heracross:$l$b$-#d$C$7;hippopotas:$`$)$0#b#f#[;hippowdon:%.$T$Z$$$)#k;hitmonchan:$M$M$1#_$R$.;hitmonlee:$M$]#q#_$R$9;hitmontop:$M$C$C#_$R$&;ho-oh:%+$g$>$R%#$>;honchkrow:%$$b#p$M#p$(;hoothoot:$W#Y#Y#`#t#n;hoppip:$>#_#d#_#s#n;horsea:$7#d$&$&#T#x;houndoom:$g$>#n$R$2$C;houndour:$H#x#Y$2#n#};huntail:$R$L$M$B$-#p;hypno:$q$*$&$*$W$#;igglybuff:$v#Y#J#d#O#J;illumise:$]#k#s$*$-$7;infernape:$h$L$($L$($P;ivysaur:$W#z#{$2$2#x;jigglypuff:%5#i#O#i#T#O;jirachi:%$$H$H$H$H$H;jolteon:$]#}#x$R$C$g;jumpluff:$g#s$&#s$7$R;jynx:$]#n#_$W$C$C;kabuto:$7$2$>#s#i#s;kabutops:$W$W$M#}$&$2;kadabra:$C#_#Y$]$&$M;kakuna:$H#T#n#T#T#_;kangaskhan:%*$C$2#d$2$>;kecleon:$W$>$&#x$]#d;kingdra:$g$C$C$C$C$7;kingler:$R$g$W#n#n$-;kirlia:$A#_#_#}#s#n;koffing:$C#}$C#x#i#_;krabby:$7$M$>#T#T#n;kricketot:$@#T#e#T#e#T;kricketune:$i$7#o#s#o#};kyogre:%$$H$>${$q$>;lairon:$W$>$q#n#n#d;lanturn:%A#v#v$.$.$#;lapras:%F$7$2$7$C#x;larvitar:$M#|#n#i#n#e;latias:$l$2$>$R$g$R;latios:$l$>$2$g$R$R;leafeon:$]$R$g#x#}$C;ledian:$R#_#n#s$R$7;ledyba:$C#O#Y#d$2#s;lickilicky:%0$7$C$2$C#n;lickitung:$v#s$-#x$-#Y;lileep:$^#e$/#y$9#R;linoone:$j$&#y#n#y$H;lombre:$W#n#n#x$&#n;lopunny:$]$.$6#r$D$M;lotad:$C#Y#Y#d#n#Y;loudred:$p$(#g$(#g#l;lucario:$b$R$&$W$&$>;ludicolo:$l$&$&$>$H$&;lugia:%+$>$g$>%#$R;lumineon:$a$%$.$%$8$?;lunatone:$b#s#}$C$7$&;luvdisc:$F#Y#s#d#}$E;luxio:$W$7#m#x#m#x;luxray:$l$]$1$C$1$&;machamp:$v$g$2#}$7#s;machoke:$l$H$&#n#x#i;machop:$b$2#n#_#_#_;magby:$H$-#a$&#s$5;magcargo:$M#n$]$2$2#Y;magikarp:$-#E#s#J#O$2;magmar:$]$C#u$H$7$A;magmortar:$g$C$#$b$C$5;magnemite:$2#_$&$C#s#i;magneton:$M#x$C$]$&$&;magnezone:$b$&$W$g$>#x;makuhita:$d#x#Y#O#Y#T;mamoswine:%0$g$2$&#x$2;manaphy:%$$H$H$H$H$H;manectric:$b$-#x$M#x$M;mankey:$C$2#_#_#i$&;mantine:$]#d$&$2$q$&;mantyke:$H#O#n#x$]#n;mareep:$R#d#d#}#i#_;marill:$b#O#n#O#n#d;marowak:$W$2$R#n$2#i;marshtomp:$b$7$&#x$&#n;masquerain:$b#x#z$2$4#x;mawile:$M$7$7#s#s#n;medicham:$W#x$-#x$-$2;meditite:$7#d#s#d#s#x;meganium:$l$4$H$5$H$2;meowth:$C#i#_#d#d$>;mesprit:$l$M$M$M$M$2;metagross:$l$l$g$C$>$&;metang:$W$-$H#s$2#n;metapod:$M#O#s#T#T#Y;mew:%$$H$H$H$H$H;mewtwo:%+$R$>%#$>$g;mightyena:$b$>$&#x#x$&;milotic:${#x$1$H$b$3;miltank:${$2$M#d$&$H;mime-jr:$-#T#i$&$>#x;minun:$W#d#n$-$7$C;misdreavus:$W#x#x$7$7$7;mismagius:$W#x#x$M$M$M;moltres:$v$H$>$b$7$>;monferno:$[$0#p$0#p$3;mothim:$b$B#n$B#n#~;mr-mime:$C#i#}$H$]$>;mudkip:$M$&#n#n#n#d;muk:%*$M$-#}$H#n;munchlax:%K$7#d#d$7#@;murkrow:$W$7#f$7#f$?;natu:$C#n#i$&#i$&;nidoking:$m$@$/$7$-$7;nidoqueen:$v$4$9$-$7$.;nidoran-f:$R#k#p#d#d#e;nidoran-m:$I#u#d#d#d#n;nidorina:$b#z$##s#s#t;nidorino:$X$)#u#s#s#};nincada:$8#i$>#Y#Y#d;ninetales:$e$.$-$3$H$H;ninjask:$X$>#i#n#n%*;noctowl:%$#n#n$.$D$&;nosepass:$7#i$l#i$>#Y;numel:$W#x#d#}#i#_;nuzleaf:$b$&#d#x#d#x;octillery:$g$M$-$M$-#i;oddish:$H#n#s$-#}#Y;omanyte:$>#d$H$>#s#_;omastar:$b#x$b$W$&#s;onix:$>#i%*#Y#i$&;pachirisu:$W#i$&#i$>$C;palkia:$v$]$H${$]$H;paras:$>$&#s#i#s#T;parasect:$W$C$2#x$2#Y;pelipper:$W#n$H$7$&#};persian:$]$&#x#}#}$W;phanpy:$v#x#x#d#d#d;phione:$l$2$2$2$2$2;pichu:$-#d#J#_#_#x;pidgeot:$o$2$-$&$&$?;pidgeotto:$Z#x#s#n#n$(;pidgey:$C#i#d#_#_#t;pikachu:$>#s#Y#n#d$>;piloswine:%$$H$2#x#x#n;pineco:$M#}$>#_#_#J;pinsir:$]$b$H#s$&$7;piplup:$P#o#q#y#t#d;plusle:$W#n#d$7$-$C;politoed:$v$-$-$>$H$&;poliwag:$C#n#d#d#d$>;poliwhirl:$]#}#}#n#n$>;poliwrath:$v$7$C$&$>$&;ponyta:$M$7#s#}#}$>;poochyena:$>#s#_#Y#Y#_;porygon:$]#x$&$7$-#d;porygon-z:$q$2$&$l$-$>;porygon2:$q$2$>$M$C#x;primeape:$]$M#x#x$&$C;prinplup:$[#~$$$3$.#n;probopass:$W#s$v$-${#d;psyduck:$M#p#l#}#n#s;pupitar:$b$6$&#}$&#o;purugly:$c$4#|#|#w$T;quagsire:${$7$7#}#}#_;quilava:$U#|#v$2#}$2;qwilfish:$]$C$-#s#s$7;raichu:$W$>#s$>$2$H;raikou:$v$7$-$W$H$W;ralts:$5#T#T#i#_#d;rampardos:$}%0#x#}#n#v;rapidash:$]$H$&$2$2$M;raticate:$R$3#x#n$&$E;rattata:$7#t#_#T#_$);rayquaza:%*${$>${$>$C;regice:$l#n$H$H%U#n;regigigas:%0%*$R$2$R$H;regirock:$l$H%U#n$H#n;registeel:$l$-${$-${#n;relicanth:%$$>$g#i#}#s;remoraid:$>#}#_#}#_#};rhydon:%*$g$]#i#i#d;rhyhorn:$l$7$C#Y#Y#T;rhyperior:%5$q$g#s#s#d;riolu:$C$&#d#_#d#x;roselia:$M#x#i$H$2#};roserade:$W$&#s$b$M$>;rotom:$M#n$/$C$/$?;rotom-fan:$M#}$O$M$O$8;rotom-frost:$M#}$O$M$O$8;rotom-heat:$M#}$O$M$O$8;rotom-mow:$M#}$O$M$O$8;rotom-wash:$M#}$O$M$O$8;sableye:$M$-$-#}#}#n;salamence:${$l$2$R$2$H;sandshrew:$M$-$7#O#Y#d;sandslash:$g$H$R#i#s#};sceptile:$b$7#}$M$7$];scizor:$b$g$H#s$2#};scyther:$b$R$2#s$2$M;seadra:$R#}$C$C#i$7;seaking:$l$@#}#}$2$$;sealeo:$v#x$&$-$&#i;seedot:$C#d#n#Y#Y#Y;seel:$]#i#s#i$&#i;sentret:$>#j#^#_#i#O;seviper:$e$H#x$H#x#};sharpedo:$b$]#d$C#d$C;shaymin-land:%$$H$H$H$H$H;shaymin-sky:%$$K$-$]$-$d;shedinja:#$$>#i#Y#Y#d;shelgon:$]$C$H#x#n#n;shellder:$7#}$H#i#T#d;shellos:$h#l#l#u#z#^;shieldon:$7#f$Z#f$<#Y;shiftry:$v$H#x$>#x$2;shinx:$H#}#^#d#^#i;shroomish:$W#d#x#d#x#_;shuckle:$-#E%t#E%t#@;shuppet:$G$-#_#{#]#i;silcoon:$M#_#s#T#T#J;skarmory:$]$2$q#d$&$&;skiploom:$R#i#n#i#}$2;skitty:$M#i#i#_#_#n;skorupi:$C#n$>#Y#s#};skuntank:%($A$#$(#y$6;slaking:%Z%*$H$C#}$H;slakoth:$W#x#x#_#_#Y;slowbro:${$-$R$H$2#Y;slowking:${$-$2$H$R#Y;slowpoke:$v#}#}#d#d#J;slugma:$C#d#d$&#d#O;smeargle:$R#O#_#O#i$-;smoochum:$H#Y#J$7#}#};sneasel:$R$C#s#_$-$W;snorlax:%e$R#}#}$R#Y;snorunt:$M#n#n#n#n#n;snover:$W#z#n#z#x#d;snubbull:$W$2#n#d#d#Y;solrock:$b$C$7#s#}$&;spearow:$C#x#Y#Z#Z$&;spheal:$b#d#n#s#n#T;spinarak:$C#x#d#d#d#Y;spinda:$W#x#x#x#x#x;spiritomb:$M$@$P$@$P#_;spoink:$W#T#_$&$2#x;squirtle:$G#l#}#n#|#g;stantler:$e$C#z$7#}$7;staraptor:$q$]$&#n#n$H;staravia:$R$-#n#d#d$2;starly:$C#s#Y#Y#Y#x;starmie:$W$-$7$H$7$W;staryu:$7#i#s$&#s$7;steelix:$g$7%U#s#}#Y;stunky:$Z#{#k#e#e$+;sudowoodo:$b$H$W#Y#}#Y;suicune:%$$-$W$>$W$7;sunflora:$g$-#s$M$7#Y;sunkern:$7#Y#Y#Y#Y#Y;surskit:$C#Y#[#n#p#};swablu:$H#d#x#d$-#n;swalot:%$$*$5$*$5#s;swampert:%$$R$>$7$>#x;swellow:$W$7#x#n#n$b;swinub:$M#n#d#Y#Y#n;taillow:$C#s#Y#Y#Y$7;tangela:$]#s$W$H#d#x;tangrowth:%$$H$b$R#n#n;tauros:$g$H$C#d$&$R;teddiursa:$W$2#n#n#n#d;tentacool:$C#d#_#n$H$&;tentacruel:$l$&#}$2$]$H;togekiss:$q#n$C$]$W$2;togepi:$>#O#}#d#}#O;togetic:$R#d$7$2$M#d;torchic:$H#x#d$&#n#i;torkoal:$b$7$q$7$&#O;torterra:${$Q$M$-$7#t;totodile:$M#}#|#h#l#g;toxicroak:$o$N#}$8#}$7;trapinch:$H$H#i#i#i#E;treecko:$C#i#_#}#s$&;tropius:%#$$$5$)$9#o;turtwig:$R$$#|#i#s#Z;typhlosion:$j$6$0$Q$7$H;tyranitar:%$$k$R$C$H#y;tyrogue:$>#_#_#_#_#_;umbreon:${#}$R#x$g#};unown:$K$)#l$)#l#l;ursaring:$v$g$-$-$-#s;uxie:$g$-$g$-$g$C;vaporeon:%F#}#x$R$C#};venomoth:$b#}#x$>$-$>;venonat:$W#s#n#d#s#i;venusaur:$l$4$5$H$H$2;vespiquen:$b$2$J$2$J#d;vibrava:$M$&#n#n#n$&;victreebel:$l$M#}$H#x$&;vigoroth:$l$2$2#s#s$>;vileplume:$g$2$7$H$>#n;volbeat:$]$*#s#k$-$7;voltorb:$C#Y#n#s#s$H;vulpix:$A#e#d#n#}#};wailmer:%F$&#_$&#_#x;wailord:%o$>#i$>#i#x;walrein:%0$2$>$C$>#};wartortle:$V#{$2#}$2#v;weavile:$b$]#}#i$7$b;weedle:$C#_#Y#O#O#n;weepinbell:$]$>#n$7#i#s;weezing:$]$>$]$7$&#x;whiscash:%0$0$*$.$(#x;whismur:$[#o#R#o#R#W;wigglytuff:%P$&#i$-#n#i;wingull:$C#Y#Y#s#Y$7;wobbuffet:&(#]#v#]#v#];wooper:$R#i#i#T#T#J;wormadam-plant:$W#w$7$1$M#`;wormadam-sandy:$W$1$M#w$7#`;wormadam-trash:$W$%$C$%$C#`;wurmple:$H#i#_#O#Y#O;wynaut:${#R#l#R#l#R;xatu:$]$-$&$C$&$C;yanma:$]#}#i$-#i$C;yanmega:$r$.$8$X#t$C;zangoose:$e$W#x#x#x$>;zapdos:$v$>$7$b$>$H;zigzagoon:$A#Y#e#Y#e#x;zubat:$C#i#_#Y#d#s'.split(";"):
 _k,_v=_e.split(":")
 _SP[_k]=tuple(_AI[_v[i]]*_B+_AI[_v[i+1]] for i in range(0,12,2))
_MV={}
for _e in 'absorb:&*8#nf*;acid:)0*;aerial-ace:*3a;aeroblast:*Wa#oPH;air-cutter:*RQ#oPH;air-slash:*Tl;ancient-power:-U^;aqua-jet:$JI#xPH;aqua-tail:$P/;arm-thrust:(*x#nPY;assurance:/7[;astonish:-p[;attack-order:+Wm#oPH;aura-sphere:(S};aurora-beam:&n<;avalanche:&O<#EPH;barrage:#$l#nPY;beat-up:/3##nPs;bide:##.#xPH;bind:#$j;bite:/8i;blast-burn:$7Z;blaze-kick:#ld#oPH;blizzard:&tR;body-slam:#.s;bone-club:)RD;bone-rush:)Mg#nPY;bonemerang:)P^#nPV;bounce:*6Q;brave-bird:*<V#nBg;brick-break:(2o;brine:$kd;bubble:$fT;bubble-beam:$kd;bug-bite:+TE;bug-buzz:+v8;bullet-punch:/tA#xPH;bullet-seed:%f`#nPY;charge-beam:%Lm;chatter:*S*;clamp:$Ij;close-combat:(7~;comet-punch:#%0#nPY;confusion:+3k;constrict:#$<;counter:()6#9PH;covet:#(d;crabhammer:$P.#oPH;cross-chop:(5`#oPH;cross-poison:(p-#oPH;crunch:/=(;crush-claw:#-e;crush-grip:##-;cut:#)p;dark-pulse:/ZP;dig:)T-;discharge:%P>;dive:$N~;dizzy-punch:#-1;doom-desire:0Bu;double-edge:#2u#nBg;double-hit:#(-#nPV;double-kick:(-`#nPV;double-slap:#$l#nPY;draco-meteor:.~R;dragon-breath:.uC;dragon-claw:.Y6;dragon-pulse:.xk;dragon-rage:.nL;dragon-rush:.[M;drain-punch:(1-#nf*;dream-eater:+9T#nf*;drill-peck:*5z;dynamic-punch:(5];earth-power:)sb;earthquake:)VI;egg-bomb:#0U;ember:$)|;endeavor:##-;energy-ball:&2/;eruption:$7];explosion:#Cp;extrasensory:+78;extreme-speed:#.@$&PH;facade:#-1;fake-out:#(d$2PH;false-swipe:#(d;feint:#)q$&PH;feint-attack:/8j;fire-blast:$40;fire-fang:#jJ;fire-punch:#kX;fire-spin:$&%;fissure:)Jn;flail:##-;flame-wheel:#iq;flamethrower:$1@;flare-blitz:#ph#nBg;flash-cannon:0>C;fling:/1r;fly:*7+;focus-blast:(WE;focus-punch:(=M#OPH;force-palm:(1-;frenzy-plant:&<1;frustration:##-;fury-attack:#$l#nPY;fury-cutter:+NZ;fury-swipes:#%/#nPY;future-sight:+76;giga-drain:&/o#nf*;giga-impact:#6B;grass-knot:&&x;guillotine:###;gunk-shot:(uk;gust:*Pk;gyro-ball:/oe;hammer-arm:(5b;head-smash:-BR#n9d;headbutt:#-1;heat-wave:$1q;hidden-power:/YC;high-jump-kick:(5b;horn-attack:#+X;horn-drill:###;hydro-cannon:$uM;hydro-pump:$q|;hyper-beam:#Uh;hyper-fang:#.>;hyper-voice:#Ns;ice-ball:&Kk;ice-beam:&qd;ice-fang:&On;ice-punch:&P|;ice-shard:&Lz#xPH;icicle-spear:&IR#nPY;icy-wind:&m+;iron-head:/xv;iron-tail:/{1;judgment:#P$;jump-kick:(3{;karate-chop:(/z#oPH;knock-off:/42;last-resort:#4&;lava-plume:$/X;leaf-blade:%oq#oPH;leaf-storm:&8~;leech-life:+Oi#nf*;lick:-oN;low-kick:()6;luster-purge:+8z;mach-punch:(.m#xPH;magical-leaf:&/p;magma-storm:$4-;magnet-bomb:/v];magnitude:)Jv;mega-drain:&-T#nf*;mega-kick:#2p;mega-punch:#.=;megahorn:+[7;metal-burst:/oe;metal-claw:/uM;meteor-mash:/{3;mirror-coat:+.%#9PH;mirror-shot:0<X;mist-ball:+6*;mud-bomb:)pj;mud-shot:)o_;mud-slap:)k^;muddy-water:$o.;natural-gift:##-;needle-arm:%lI;night-shade:.0Y;night-slash:/9v#oPH;octazooka:$ka;ominous-wind:.7P;outrage:.^m;overheat:$6M;pay-day:#(d;payback:/7[;peck:*0k;petal-dance:&3>;pin-missile:+O%#nPY;pluck:*3`;poison-fang:(mm;poison-jab:(q<;poison-sting:(ik;poison-tail:(mm#oPH;pound:#(d;powder-snow:&kG;power-gem:-Vk;power-whip:%s=;present:##*;psybeam:+5R;psychic:+8G;psycho-boost:+@-;psycho-cut:*r`#oPH;psywave:+-};punishment:/8i;pursuit:/6N;quick-attack:#(d#xPH;rage:#%I;rapid-spin:#%I;razor-leaf:%kn#oPH;razor-wind:#Mf#oPH;return:##-;revenge:(1-#EPH;reversal:()6;roar-of-time:/#`;rock-blast:-20#nPY;rock-climb:#/J;rock-slide:-7v;rock-smash:(.m;rock-throw:-5%;rock-tomb:-5#;rock-wrecker:-BT;rolling-kick:(1);rollout:-2g;sacred-fire:#nL;sand-tomb:)LW;scratch:#(d;secret-power:#-1;seed-bomb:%nd;seed-flare:&6c;seismic-toss:()6;self-destruct:#>+;shadow-ball:.9k;shadow-claw:-u6#oPH;shadow-force:-zz;shadow-punch:-t);shadow-sneak:-qi#xPH;sheer-cold:&fc;shock-wave:%M};signal-beam:+tR;silver-wind:+rk;skull-bash:#0Z;sky-attack:*>o#oPH;sky-uppercut:(3z;slam:#.9;slash:#-1#oPH;sludge:)2z;sludge-bomb:)5o;smelling-salts:#*~;smog:)-e;snore:#I/;solar-beam:&6f;sonic-boom:#DR;spacial-rend:.yw#oPH;spark:%//;spike-cannon:#%I#nPY;spit-up:#DT;steel-wing:/wg;stomp:#+X;stone-edge:-<i#oPH;strength:#.@;submission:(3E#nF&;sucker-punch:/=(#xPH;super-fang:##*;superpower:(7~;surf:$o1;swift:#KL;tackle:#(.;take-down:#/J#nF&;thief:/6N;thrash:#/M;thunder:%Tm;thunder-fang:%/.;thunder-punch:%0>;thunder-shock:%Kb;thunderbolt:%Q~;tri-attack:#Mf;triple-kick:(*C#nP^;trump-card:#DU;twineedle:+PC#nPV;twister:.s%;u-turn:+UR;uproar:#J>;vacuum-wave:(N8#xPH;vice-grip:#*K;vine-whip:%iT;vital-throw:(2=#dPH;volt-tackle:%5M#nBg;wake-up-slap:(1-;water-gun:$ho;water-pulse:$k/;water-spout:$uO;waterfall:$N~;weather-ball:#J>;whirlpool:$et;wing-attack:*3`;wood-hammer:%s@#nBg;wrap:#$l;wring-out:#DT;x-scissor:+V`;zap-cannon:%Tl;zen-headbutt:*sk'.split(";"):
 _k,_v=_e.split(":")
 _n=(_AI[_v[0]]*_B+_AI[_v[1]])*_B+_AI[_v[2]]
 _ac=_AC[_n%_AN];_n//=_AN;_pw=_n%256;_tc=_n//256
 _pr=_cr=_dr=_mn=_mx=0
 if len(_v)>3:
  _e1=_AI[_v[3]]*_B+_AI[_v[4]];_pr=_e1//10-7;_cr=_e1%10
  _e2=_AI[_v[5]]*_B+_AI[_v[6]];_dr=_e2//36-100;_hm=_e2%36;_mn=_hm//6;_mx=_hm%6
 _MV[_k]=(_T[_tc//2],_tc%2,_pw,_ac,_pr,_cr,_dr,_mn,_mx)
_CP=(0.0625,0.125,0.25,1.0/3.0,0.5)
_FX={"sonic-boom":20,"dragon-rage":40,"seismic-toss":50,"night-shade":50}
_OH={"guillotine","horn-drill","fissure","sheer-cold"}
_SPC={"fire","water","grass","electric","ice","psychic","dragon","dark"}
def _sm(s):
 s=-6 if s<-6 else(6 if s>6 else int(s))
 return (2.0+s)*0.5 if s>=0 else 2.0/(2.0-s)
def _am(s):
 s=-6 if s<-6 else(6 if s>6 else int(s))
 return (3.0+s)/3.0 if s>=0 else 3.0/(3.0-s)
def _eff(mt,dt):
 ri=_TI.get(mt)
 if ri is None:return 1.0
 row=_TC[ri];m=1.0
 for d in dt:
  di=_TI.get(d)
  if di is not None:m*=row[di]
 return m
def _mst(mon):
 st=mon.get("stats")
 if st and "hp" in st:return (int(st["hp"]),int(st["atk"]),int(st["def"]),int(st["spa"]),int(st["spd"]),int(st["spe"]))
 return _SP.get(str(mon.get("species") or "").strip().lower(),(150,100,100,100,100,100))
def _spe(mon,st):
 s=int((mon.get("stat_stages") or {}).get("speed",0) or 0)
 v=int(st[5]*_sm(s))
 if mon.get("status")=="paralysis":v=int(v*0.25)
 return v if v>1 else 1
def _mi(m):
 if isinstance(m,str):
  mid=m.strip().lower();r=_MV.get(mid)
  return (mid,)+r if r else (mid,"normal",0,0,100,0,0,0,0,0)
 mid=str(m.get("identifier") or "").strip().lower();r=_MV.get(mid)
 if r:return (mid,)+r
 c=1 if m.get("category")=="special" else(2 if m.get("category")=="status" else 0)
 return (mid,m.get("type") or "normal",c,int(m.get("power") or 0),101 if m.get("accuracy") is None else int(m.get("accuracy")),0,0,0,0,0)
def _hit(ast,at,asg,abn,dst,dt,dsg,mv,roll,cr):
 mid,mt,c,pw,_,_,_,_,_,_=mv
 if c==2:return 0
 e=_eff(mt,dt)
 if e<=0.0:return 0
 if mid in _FX:return _FX[mid]
 if mid in _OH:return dst[0]
 if pw<=0:return 0
 if c==0:ab,db=ast[1],dst[2];asv=int(asg.get("attack",0) or 0);dsv=int(dsg.get("defense",0) or 0)
 else:ab,db=ast[3],dst[4];asv=int(asg.get("sp_atk",0) or 0);dsv=int(dsg.get("sp_def",0) or 0)
 if cr:
  if asv<0:asv=0
  if dsv>0:dsv=0
 a=int(ab*_sm(asv));d=int(db*_sm(dsv))
 if d<1:d=1
 s1=(22*pw*a//d)//50
 if abn and c==0:s1//=2
 s3=s1+2
 if cr:s3*=2
 s5=(s3*roll)//100
 if mt in at:s5=int(s5*1.5)
 return int(s5*e)
def _evm(am,ast,dm,dst,dhp,mv):
 mid,mt,c,pw,ra,pr,cr,dr,mn,mx=mv
 if c==2:return (0.0,0,0,0.0,1.0,pr,0.0,0.0)
 at=am.get("types") or ();dt=dm.get("types") or ()
 asg=am.get("stat_stages") or {};dsg=dm.get("stat_stages") or {};abn=(am.get("status")=="burn")
 if mid in _OH:
  d=dst[0];return (d*0.30,0,d,0.30 if d>=dhp else 0.0,0.30,pr,0.0,0.0)
 if ra>100:acc=1.0
 else:
  ea=int(ra*_am(int(asg.get("accuracy",0) or 0)-int(dsg.get("evasion",0) or 0)))
  acc=0.0 if ea<=0 else(1.0 if ea>=100 else ea/100.0)
 d85=_hit(ast,at,asg,abn,dst,dt,dsg,mv,85,False)
 if d85==0 and _hit(ast,at,asg,abn,dst,dt,dsg,mv,100,False)==0:return (0.0,0,0,0.0,acc,pr,0.0,0.0)
 d92=_hit(ast,at,asg,abn,dst,dt,dsg,mv,92,False);d100=_hit(ast,at,asg,abn,dst,dt,dsg,mv,100,False)
 dc85=_hit(ast,at,asg,abn,dst,dt,dsg,mv,85,True);dc92=_hit(ast,at,asg,abn,dst,dt,dsg,mv,92,True);dc100=_hit(ast,at,asg,abn,dst,dt,dsg,mv,100,True)
 if mx>1:
  if mn and mn==mx:ha,hl=float(mn),mn
  else:ha,hl=3.0,2
 else:ha,hl=1.0,1
 pc=_CP[4 if cr>4 else(0 if cr<0 else cr)]
 ed=((1.0-pc)*d92+pc*dc92)*ha*acc
 def _rk(lo,hi):
  al,ah=lo*ha,hi*ha
  if al>=dhp:return 1.0
  if ah<dhp:return 0.0
  return max(0.0,min(1.0,(ah-dhp+1.0)/max(1.0,ah-al+1.0)))
 kp=acc*((1.0-pc)*_rk(d85,d100)+pc*_rk(dc85,dc100))
 return (ed,d85*hl,dc100*(mx if mx>1 else 1),kp,acc,pr,(-dr/100.0 if dr<0 else 0.0),(dr/100.0 if dr>0 else 0.0))
def _ocands(om,ost):
 kn=list(om.get("known_moves") or ())
 out,seen,utc=[],set(),set()
 for mid in kn:
  m=_mi(mid)
  if m[0] not in seen and m[2]!=2 and m[3]>0:seen.add(m[0]);utc.add((m[1],m[2]));out.append((1.0,m))
 if len(kn)<4:
  a,sa=ost[1],ost[3];ts=om.get("types") or ["normal"]
  cats=(0,) if a>=sa+20 else((1,) if sa>=a+20 else(0,1))
  for t in ts:
   cd=1 if t in _SPC else 0
   for c in cats:
    if (t,c) not in utc:out.append((0.75 if c==cd else 0.55,("_s_"+t,t,c,95,100,0,0,0,0,0)))
  cw=0.22 if len(kn)==0 else(0.15 if len(known_c:=kn)==1 else 0.08)
  if "water" in ts and ("ice",1) not in utc:out.append((0.65 if len(kn)<2 else 0.45,("_c_ice","ice",1,95,100,0,0,0,0,0)))
  if a>=sa-10:
   for ct in ("ground","rock"):
    if (ct,0) not in utc and ct not in ts:out.append((cw,("_c_"+ct,ct,0,95,95,0,0,0,0,0)))
   if a>=115 and ("fighting",0) not in utc and "fighting" not in ts:out.append((cw,("_c_fgt","fighting",0,85,100,0,0,0,0,0)))
  if sa>=a-10:
   for ct in ("ice","electric","fire","ghost"):
    if (ct,1) not in utc and ct not in ts:out.append((cw,("_c_"+ct,ct,1,90,100,0,0,0,0,0)))
 return out or [(1.0,("tackle","normal",0,50,100,0,0,0,0,0))]
def _odist(om,ost,oc,mm,mst,mhp):
 sc=[]
 for w,mv in oc:
  ev,dn,_,kp,ac,pr,rc,dr=_evm(om,ost,mm,mst,mhp,mv)
  s=(min(ev,mhp*1.1)+(mhp*0.45 if(dn>=mhp and ac>=0.95) else 0.0)+pr*12.0)*w
  sc.append((s,ev,kp,pr,rc,dr))
 sc.sort(key=lambda x:x[0],reverse=True)
 s0=sc[0]
 if len(sc)==1 or s0[0]<=0.0 or sc[1][0]<0.35*s0[0]:return [(1.0,s0[1],s0[2],s0[3],s0[4],s0[5])]
 s1=sc[1]
 return [(0.72,s0[1],s0[2],s0[3],s0[4],s0[5]),(0.28,s1[1],s1[2],s1[3],s1[4],s1[5])]
def _mpw(st,mvs):
 off=max(st[1],st[3]);blk=(st[0]*(st[2]+st[4]))/26000.0;bp=0.0
 for m in mvs:
  if (m.get("pp") or 0)>0 and (m.get("power") or 0)>bp:bp=m.get("power") or 0
 mf=1.0 if bp>=75 else(0.75 if bp>=50 else 0.45)
 r=(off/120.0*0.50+blk*0.30+st[5]/100.0*0.25)*mf
 return 0.30 if r<0.30 else(1.35 if r>1.35 else r)
def _bmy(mm,mst,om,ost,ohp):
 bs=-1.0;bt=(0.0,0,0,0.0,1.0,0,0.0,0.0)
 for m in (mm.get("moves") or ()):
  if (m.get("pp") or 0)<=0:continue
  ev,dn,dx,kp,ac,pr,rc,dr=_evm(mm,mst,om,ost,ohp,_mi(m))
  s=min(ev,ohp*1.15)+(ohp*0.45 if(dn>=ohp and ac>=0.95) else 0.0)+pr*12.0
  if s>bs:bs=s;bt=(ev,dn,dx,kp,ac,pr,rc,dr)
 return bt
def _cv(mm,mst,mhp,mv,om,ost,ohp,oc):
 mx,ox=float(mst[0]),float(ost[0])
 if ohp<=0.5:return 1.05+mv*max(0.0,min(1.0,mhp/mx))*0.90
 if mhp<=0.5:return -mv+(1.0-max(0.0,min(1.0,ohp/ox)))*0.85-0.15
 me,_,_,mk,_,mp,mr,md=_bmy(mm,mst,om,ost,ohp)
 od=_odist(om,ost,oc,mm,mst,mhp)
 oe=sum(p*e for p,e,_,_,_,_ in od);ok=sum(p*k for p,_,k,_,_,_ in od);op=od[0][3]
 ms,os=_spe(mm,mst),_spe(om,ost)
 pf=1.0 if(mp>op or(mp==op and ms>os)) else(0.0 if(mp<op or(mp==op and ms<os)) else 0.5)
 mt=1 if (mk>=0.65 or me>=ohp) else min(12,int(ohp/max(1.0,me)+0.999))
 ot=1 if (ok>=0.50 or oe>=mhp) else min(12,int(mhp/max(1.0,oe)+0.999))
 ofrac=ohp/ox
 # Always reward lower remaining opp HP and fewer turns; account for move order (pf) on last-hit trades
 if mt<ot or (mt==ot and pf>0.5):
  ohits=((1.0-mk if mt==1 else max(0.0,(mt-1.0)-(mk if mt==2 else 0.0))) if pf>0.5 else(float(mt) if pf<0.5 else max(0.0,mt-0.5)))
  rem=max(0.0,mhp-oe*ohits-min(ohp,me)*mr)/mx
  return 1.0+mv*rem*0.90-ofrac*0.25-mt*0.04
 if ot<mt or (ot==mt and pf<0.5):
  mhits=(float(ot) if pf>0.5 else((1.0-ok if ot==1 else max(0.0,ot-1.0)) if pf<0.5 else max(0.0,ot-0.5)))
  ro_end=max(0.0,ohp-me*mhits)/ox
  return -mv+(1.0-ro_end)*0.90-ofrac*0.15
 ohits=max(0.0,mt-0.5-mk*0.5)
 mhits=max(0.0,ot-0.5-ok*0.5)
 ro_end=max(0.0,ohp-me*mhits)/ox
 rem=max(0.0,mhp-oe*ohits)/mx
 return 0.5*(1.0+mv*rem*0.90-ofrac*0.25)+0.5*(-mv+(1.0-ro_end)*0.90-ofrac*0.15)
def choose_move(state):
 try:
  legal=state.get("legal_actions") or ()
  if not legal:return {"action":"struggle"}
  ma=[a for a in legal if a.get("action")=="move"]
  sa=[a for a in legal if a.get("action")=="switch"]
  if any(a.get("action")=="struggle" for a in legal) and not ma:return {"action":"struggle"}
  ac=state.get("active_pokemon") or {};op=state.get("opponent_active") or {}
  bn=state.get("bench") or ();turn=int(state.get("turn") or 1)
  ost=_mst(op);ox=float(ost[0])
  opct=float(op.get("hp_percent") if op.get("hp_percent") is not None else 100.0)
  ohp=max(1.0,float(round(ox*opct/100.0)));oc=_ocands(op,ost)
  bm={b.get("index"):b for b in bn}
  alive=1+sum(1 for b in bn if not b.get("fainted") and (b.get("current_hp") or 0)>0)
  opp_rem=int(state.get("opponent_remaining_count") or 6)
  if not ma and sa:
   if len(sa)==1:return sa[0]
   bsa,bv=sa[0],-1e9
   max_bv=max((_mpw(_mst(bm[a.get("index")]),bm[a.get("index")].get("moves") or ()) for a in sa if a.get("index") in bm and not bm[a.get("index")].get("fainted")),default=1.0)
   cands=[]
   for a in sa:
    mon=bm.get(a.get("index"))
    if not mon or mon.get("fainted"):continue
    bst=_mst(mon);bhp=float(mon.get("current_hp") or 0)
    if bhp<=0:continue
    bval=_mpw(bst,mon.get("moves") or ())
    me_b,_,_,mk_b,_,mp_b,_,_=_bmy(mon,bst,op,ost,ohp)
    v=_cv(mon,bst,bhp,bval,op,ost,ohp,oc)
    od_b=_odist(op,ost,oc,mon,bst,bhp);oe_b=sum(p*e for p,e,_,_,_,_ in od_b);op_b=od_b[0][3]
    worst_oe=max((_evm(op,ost,mon,bst,bhp,mv)[0] for w,mv in oc if w>=0.25),default=oe_b)
    fast_b=(mp_b>op_b or(mp_b==op_b and _spe(mon,bst)>_spe(op,ost)))
    if mk_b>=0.90 and fast_b:v+=0.25+(1.35-bval)*0.22
    cands.append((v,bval,mk_b,fast_b,worst_oe,bhp,me_b,a))
   has_alt_winner=any(c[0]>0.40 and c[1]<max_bv-0.04 for c in cands)
   has_cheap_breaker=any(c[1]<1.00 and c[3] and c[6]>=0.85*ohp for c in cands)
   for v,bval,mk_b,fast_b,worst_oe,bhp,me_b,a in cands:
    # Preserve top closer when opp still has >=3 Pokemon and another teammate handles the matchup
    if opp_rem>=3 and alive>=3 and bval>=max_bv-0.04 and bval>=1.15:
     if has_alt_winner or mk_b<0.90 or not fast_b or worst_oe>=0.45*bhp:
      v-=0.55 if has_alt_winner else 0.35*bval*max(0.45,min(1.2,worst_oe/max(1.0,bhp)))
    # Prefer a fast low-cost breaker that removes >=85% of chipped opp over risking carries into heavy damage
    if has_cheap_breaker and opp_rem>=3 and alive>=3:
     if bval<1.00 and fast_b and me_b>=0.85*ohp:
      v+=1.65+(1.00-bval)*0.40
     elif bval>=1.05 and (mk_b<0.75 or not fast_b or worst_oe>=0.48*bhp):
      v-=0.45
    if v>bv:bv,bsa=v,a
   return bsa
  mst=_mst(ac);mx=float(mst[0])
  mhp=float(ac.get("current_hp") if ac.get("current_hp") is not None else mx)
  mval=_mpw(mst,ac.get("moves") or ());mmvs=ac.get("moves") or ()
  ms,os=_spe(ac,mst),_spe(op,ost)
  od=_odist(op,ost,oc,ac,mst,mhp)
  ba,bsc,bk=ma[0] if ma else sa[0],-1e9,0.0
  b_mev,b_mp=0.0,0
  for a in ma:
   idx=int(a.get("index",0))
   if idx>=len(mmvs):continue
   m=mmvs[idx];pp=int(m.get("pp") or 0)
   if pp<=0:continue
   me,mdn,_,mk,mac,mp,mr,md=_evm(ac,mst,op,ost,ohp,_mi(m))
   sc=0.0;da=min(ohp,me);ro=max(0.0,ohp-me);ha=max(0.0,min(mx,mhp+da*md-da*mr))
   vak=1.15+mval*(ha/mx)*0.90 if ha>0.0 else(0.05 if alive>1 else 0.50)
   for opp_p,oe,ok,opr,_,_ in od:
    pf=1.0 if(mp>opr or(mp==opr and ms>os)) else(0.0 if(mp<opr or(mp==opr and ms<os)) else 0.5)
    if ok>0.0:
     ca=max(1.0,ha-min(ha-1.0,oe*0.70)) if ha>1.0 else ha
     vas=(1.0-ok)*_cv(ac,mst,ca,mval,op,ost,ro,oc)+ok*(-mval+(1.0-ro/ox)*0.90-0.15)
    else:
     vas=_cv(ac,mst,max(0.0,ha-oe),mval,op,ost,ro,oc)
    va=mk*vak+(1.0-mk)*vas
    vbd=-mval+(1.0-ohp/ox)*0.90-0.15
    cb=max(1.0,mhp-(oe if ok<0.05 else min(mhp-1.0,oe*0.70)))
    hb=max(0.0,min(mx,cb+da*md-da*mr))
    vbk=(1.15+mval*(hb/mx)*0.90 if hb>0.0 else(0.05 if alive>1 else 0.45)) if mk>0.0 else 0.0
    vbl=mk*vbk+(1.0-mk)*_cv(ac,mst,max(1.0,hb),mval,op,ost,ro,oc)
    vb=ok*vbd+(1.0-ok)*vbl
    sc+=opp_p*(pf*va+(1.0-pf)*vb)
   sc+=min(me,ohp)/ox*0.18+(0.04 if mp>0 else 0.0)
   if mdn>=ohp and mac>=0.99:
    sc+=0.15-mr*0.25+(0.05 if mp>0 else 0.0)
    if pp>=4:sc+=(min(me,ohp*1.4)-ohp)/ox*0.02
   if mac<0.85 and mk<0.65:sc-=(0.85-mac)*0.12
   if pp<=2:sc-=0.005
   sc+=pp*0.0001
   if sc>bsc:bsc,ba,bk,b_mev,b_mp=sc,a,mk,me,mp
  # Voluntary switch: save doomed outsped mon OR preserve healthy carry from hopeless matchup
  if sa:
   oe_a=sum(p*e for p,e,_,_,_,_ in od);ok_a=sum(p*k for p,_,k,_,_,_ in od);opr_a=od[0][3]
   pf_a=1.0 if(b_mp>opr_a or(b_mp==opr_a and ms>os)) else(0.0 if(b_mp<opr_a or(b_mp==opr_a and ms<os)) else 0.5)
   doomed=pf_a<0.5 and ok_a>=0.75 and bk<0.15
   healthy_sw=(bk<0.65 and mhp>0.40*mx and mval>=0.70 and bsc<-0.20 and (b_mev<0.45*ohp or bsc<-0.45))
   if doomed or healthy_sw:
    spen=0.22+(min(0.60,(turn-30)*0.015) if turn>30 else 0.0)
    obm,obs=None,-1.0
    for w,mv in oc:
     ev,dn,_,_,acc,pr,_,_=_evm(op,ost,ac,mst,mhp,mv)
     s=(min(ev,mhp*1.1)+(mhp*0.45 if(dn>=mhp and acc>=0.95) else 0.0)+pr*12.0)*w
     if s>obs:obs,obm=s,mv
    for a in sa:
     mon=bm.get(a.get("index"))
     if not mon or mon.get("fainted"):continue
     bhp=float(mon.get("current_hp") or 0)
     if bhp<=0:continue
     bst=_mst(mon);bmx=float(bst[0]);bval=_mpw(bst,mon.get("moves") or ())
     if obm:r_old=_evm(op,ost,mon,bst,bhp,obm);eo,ko=r_old[0],r_old[3]
     else:eo=ko=0.0
     odn=_odist(op,ost,oc,mon,bst,bhp)
     en=sum(p*e for p,e,_,_,_,_ in odn);kn=sum(p*k for p,_,k,_,_,_ in odn)
     hi=0.72*eo+0.28*en;ki=0.72*ko+0.28*kn
     if doomed and not healthy_sw:
      if ki>=0.12 or hi>=0.32*bmx:continue
      pv=_cv(mon,bst,max(1.0,bhp-hi),bval,op,ost,ohp,oc)
      if pv>0.35:
       sws=pv*(1.0-ki)+mval*max(0.15,mhp/mx)*0.35-0.16
       if sws>bsc:bsc,ba=sws,a
     else:
      if ki>=0.20 or hi>=0.52*bmx:continue
      pv=_cv(mon,bst,max(1.0,bhp-hi),bval,op,ost,ohp,oc)
      sws=pv*(1.0-ki)-ki*1.1+mval*(mhp/mx)*0.25-spen
      if sws>bsc and pv>0.25:bsc,ba=sws,a
  return ba
 except Exception:
  legal=state.get("legal_actions") or []
  return legal[0] if legal else {"action":"struggle"}
