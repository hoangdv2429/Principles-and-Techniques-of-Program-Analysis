# Bảng gọn 109 ca: mỗi ca một dòng

Bản đầy đủ (precondition, input, steps) ở `bang_duyet.md`. Câu cần trả lời cho từng ca: **ca có nêu đường dẫn hoặc request cụ thể như bước `Then` của kịch bản không?** Không thì là `khong_kiem_duoc` (kiểm lệch đối tượng, codebook 4.5).

Tìm trong toàn văn input, steps, expected của 109 ca: số ca có chữ `path`, `URL` hoặc `/v2`: 0.

| Ca | Feature | test_id | Ca kiểm gì (expected, rút gọn) | AI đề xuất | Thuỳ Anh |
|---|---|---|---|---|---|
| 1 | v2algod | 0001 | The returned pending transaction information corresponds to T and matches P. | kkd | ☐ |
| 2 | v2algod | 0002 | The information-available branch returns P corresponding to T. | kkd | ☐ |
| 3 | v2algod | 0003 | Each result contains pending transactions from its fixture and has at most M entries, including when M+1 transactions are available. No account restriction is required. | kkd | ☐ |
| 4 | v2algod | 0004 | Every returned transaction belongs to A, and every result contains at most M transactions. | kkd | ☐ |
| 5 | v2algod | 0005 | The account-unspecified branch applies no caller-specified account restriction. Every returned transaction is pending, and every returned count is at most M. | kkd | ☐ |
| 6 | v2algod | 0006 | The account-specified branch returns only pending transactions belonging to A, and each returned count is at most M. | kkd | ☐ |
| 7 | v2algod | 0007 | The operation returns available status corresponding to a round strictly greater than R; S at R+1 satisfies the requirement. | kkd | ☐ |
| 8 | v2algod | 0008 | The returned status corresponds to a round greater than R. Statuses at R and R-1 are not returned as the requested later status. | kkd | ☐ |
| 9 | v2algod | 0009 | The later-status-available branch returns a status for a round strictly greater than R. S at R+1 is eligible; statuses at R and R-1 are ineligible. | kkd | ☐ |
| 10 | v2algod | 0010 | The result corresponds to A and contains no created application parameters. | kkd | ☐ |
| 11 | v2algod | 0011 | The result corresponds to A and contains no created asset parameters. | kkd | ☐ |
| 12 | v2algod | 0012 | The result corresponds to A and contains neither created application parameters nor created asset parameters. | kkd | ☐ |
| 13 | v2algod | 0013 | The returned information corresponds to A. Presence or absence of either named parameter category is not assessed. | kkd | ☐ |
| 14 | v2algod | 0014 | The result corresponds to A and omits created application parameters. | kkd | ☐ |
| 15 | v2algod | 0015 | The result corresponds to A and omits created asset parameters. | kkd | ☐ |
| 16 | v2algod | 0016 | The result corresponds to A and omits both created application parameters and created asset parameters. | kkd | ☐ |
| 17 | v2algod | 0017 | The returned information corresponds to A. No presence or absence assertion is made for either named parameter category. | kkd | ☐ |
| 18 | v2algod | 0018 | The result is block B corresponding to R. | kkd | ☐ |
| 19 | v2algod | 0019 | The result contains H corresponding to R and none of the rest of B. | kkd | ☐ |
| 20 | v2algod | 0020 | The block branch returns B corresponding to R. | kkd | ☐ |
| 21 | v2algod | 0021 | The header-only branch returns H without the rest of B. | kkd | ☐ |
| 22 | v2algod | 0022 | The returned asset is X corresponding to A. | kkd | ☐ |
| 23 | v2algod | 0023 | The asset-available branch returns X corresponding to A. | kkd | ☐ |
| 24 | v2algod | 0024 | The returned application is X corresponding to A. | kkd | ☐ |
| 25 | v2algod | 0025 | The application-available branch returns X corresponding to A. | kkd | ☐ |
| 26 | v2algod | 0026 | The result is X matching both A and N. Neither box matching only one input is returned. | kkd | ☐ |
| 27 | v2algod | 0027 | The matching-box-available branch returns X matching both A and N. | kkd | ☐ |
| 28 | v2algod | 0028 | Every returned box belongs to A, and each result contains at most M boxes. | kkd | ☐ |
| 29 | v2algod | 0029 | Selection returns only boxes belonging to A, and each returned count is at most M. | kkd | ☐ |
| 30 | v2algod | 0030 | The result is X associated with both A and S, rather than information matching only one input. | kkd | ☐ |
| 31 | v2algod | 0031 | The corresponding-information-available branch returns X for account A and asset S together. | kkd | ☐ |
| 32 | v2algod | 0032 | The result is X associated with both A and P, rather than information matching only one input. | kkd | ☐ |
| 33 | v2algod | 0033 | The corresponding-information-available branch returns X for account A and application P together. | kkd | ☐ |
| 34 | v2algod | 0034 | The operation accepts explicit H and returns a proof corresponding to both R and T. | kkd | ☐ |
| 35 | v2algod | 0035 | Omission is accepted, and the returned proof corresponds to both R and T. No particular hash selection is asserted. | kkd | ☐ |
| 36 | v2algod | 0036 ⚠ | The proof request retains supplied hash type H. The proof-available branch returns a proof corresponding to both R and T. | kkd | ☐ |
| 37 | v2algod | 0037 | The omitted-hash-type branch accepts omission, and the proof-available branch returns a proof corresponding to both R and T. No hash selection behavior is asserted. | kkd | ☐ |
| 38 | v2algod | 0038 | The returned light block header proof is P corresponding to R. | kkd | ☐ |
| 39 | v2algod | 0039 | The proof-available branch returns light block header proof P corresponding to R. | kkd | ☐ |
| 40 | v2algod | 0040 | The returned state proof is P corresponding to R. | kkd | ☐ |
| 41 | v2algod | 0041 | The proof-available branch returns state proof P corresponding to R. | kkd | ☐ |
| 42 | v2algod | 0042 | The returned hash equals H for the block at R. | kkd | ☐ |
| 43 | v2algod | 0043 | The block-hash-available branch returns H for the block at R. | kkd | ☐ |
| 44 | v2algod | 0044 | The returned ledger state delta is D corresponding to R. | kkd | ☐ |
| 45 | v2algod | 0045 | The delta-available branch returns D corresponding to R. | kkd | ☐ |
| 46 | v2algod | 0046 | After successful setting, the current synchronization round equals R. | kkd | ☐ |
| 47 | v2algod | 0047 | Retrieval returns current synchronization round R. | kkd | ☐ |
| 48 | v2algod | 0048 | After successful unsetting, the synchronization round is no longer set. No particular unset response representation is asserted. | kkd | ☐ |
| 49 | v2algod | 0049 | The set branch updates the current synchronization round to R. | kkd | ☐ |
| 50 | v2algod | 0050 | The retrieve branch returns the currently set value R. | kkd | ☐ |
| 51 | v2algod | 0051 | The unset branch removes the setting, leaving no synchronization round set. | kkd | ☐ |
| 52 | v2algod | 0052 | The current block timestamp offset equals the supplied value O after successful setting. | kkd | ☐ |
| 53 | v2algod | 0053 | Retrieval returns O. | kkd | ☐ |
| 54 | v2algod | 0054 | The set branch updates the current offset to O. | kkd | ☐ |
| 55 | v2algod | 0055 | The retrieve branch returns current offset O. | kkd | ☐ |
| 56 | v2algod | 0056 | The returned ledger state delta is D corresponding to G. | kkd | ☐ |
| 57 | v2algod | 0057 | The delta-available branch returns D corresponding to G. | kkd | ☐ |
| 58 | v2algod | 0058 | The returned transaction group ledger state deltas correspond to R; deltas belonging solely to another round are not returned. | kkd | ☐ |
| 59 | v2algod | 0059 | The deltas-available branch returns transaction group ledger state deltas corresponding to R. | kkd | ☐ |
| 60 | v2algod | 0060 | Each returned page contains account asset information and at most L results. | kkd | ☐ |
| 61 | v2algod | 0061 | The result is a subsequent page corresponding to T and contains at most L entries. | kkd | ☐ |
| 62 | v2algod | 0062 | The retrieval-without-continuation branch returns a page of account asset information containing no more than L results. | kkd | ☐ |
| 63 | v2algod | 0063 | The valid-continuation branch returns a subsequent page corresponding to T with no more than L results. | kkd | ☐ |
| 64 | v2algod | 0064 | Each page contains at most L account application information entries. Corresponding application parameters are present for every returned entry. | kkd | ☐ |
| 65 | v2algod | 0065 | The page corresponds to continuation T, contains no more than L entries, and includes application parameters corresponding to every returned entry. | kkd | ☐ |
| 66 | v2algod | 0066 | Both calls return account application information pages with at most L entries. The continued page corresponds to T. Presence or absence of application parameters is … | kkd | ☐ |
| 67 | v2algod | 0067 | The retrieval-without-continuation branch returns a page with at most L entries. The inclusion-requested branch includes application parameters corresponding to every … | kkd | ☐ |
| 68 | v2algod | 0068 | The valid-continuation branch returns a page corresponding to T with at most L entries. Application parameters are included for every corresponding returned entry. | kkd | ☐ |
| 69 | v2algod | 0069 | Both retrieval branches return account application information pages containing at most L entries. The valid-continuation result corresponds to T. No assertion is … | kkd | ☐ |
| 70 | v2algod | 0070 | Returned identifiers correspond to transactions in the block at R; identifiers belonging solely to another block are not returned. No ordering is asserted. | kkd | ☐ |
| 71 | v2algod | 0071 | The block-available branch returns transaction identifiers corresponding to transactions in the block at R. No ordering is asserted. | kkd | ☐ |
| 72 | v2indexer | 0001 ⚠ | Each request maps A and its supplied bound or limit to the corresponding selections. Lower-bound results exclude the amount below c and retain c and the amount above; … | kkd | ☐ |
| 73 | v2indexer | 0002 ⚠ | A and every supplied criterion reach their corresponding logical selections. Amounts outside either supplied bound are excluded; equality and immediately inside … | kkd | ☐ |
| 74 | v2indexer | 0003 ⚠ | A and every supplied criterion map to their corresponding selections, and matching transactions map to results. Identifier selects its transaction within A. Prefix, … | kkd | ☐ |
| 75 | v2indexer | 0004 ⚠ | A and each supplied criterion map to their corresponding logical scope, filter or limit. Identifier returns its transaction within A. Prefix, type, signature and … | kkd | ☐ |
| 76 | v2indexer | 0005 ⚠ | A and every supplied criterion reach their corresponding selections. Matching transactions within A map to results. Identifier retains its matching transaction; … | kkd | ☐ |
| 77 | v2indexer | 0006 ⚠ | A and supplied criteria map to corresponding selections, and matching data map to results. Identifier returns its transaction within A. Prefix, transaction type, … | kkd | ☐ |
| 78 | v2indexer | 0007 ⚠ | Both requests select r and propagate the explicit option. Header-only selected returns the header without other block content. Header-only explicitly disabled maps … | kkd | ☐ |
| 79 | v2indexer | 0008 ⚠ | The step maps r to round selection and propagates the supplied option. Header-only selected returns only the header. Explicitly disabled header-only returns the … | kkd | ☐ |
| 80 | v2indexer | 0009 ⚠ | Every request selects A. Supplied r maps to historical selection and returns information as of r. Each individual exclusion maps to its corresponding category … | kkd | ☐ |
| 81 | v2indexer | 0010 ⚠ | A maps to account selection. Supplied r maps to historical selection and its historical information maps to the result. Each individually selected exclusion maps to … | kkd | ☐ |
| 82 | v2indexer | 0011 ⚠ | A maps to asset selection. The result represents A's matching information and does not substitute B's information. | kkd | ☐ |
| 83 | v2indexer | 0012 ⚠ | A maps to the asset information operation's asset selection. A's matching information maps to the returned lookup result. | kkd | ☐ |
| 84 | v2indexer | 0013 ⚠ | The search without a numeric filter is accepted. Each supplied criterion maps to its corresponding filter, limit, historical selection, restriction setting or … | kkd | ☐ |
| 85 | v2indexer | 0014 ⚠ | A search without a nonzero numeric filter is accepted. Supplied criteria map to their corresponding logical selections. Asset and authenticating address retain … | kkd | ☐ |
| 86 | v2indexer | 0015 ⚠ | The search without account and asset is accepted. Each supplied criterion maps to its corresponding filter or limit. Account, asset, identifier, prefix, type, … | kkd | ☐ |
| 87 | v2indexer | 0016 ⚠ | The no-account/no-asset branch is accepted. Supplied criteria map to corresponding filters or limit. Account and asset retain matches; identifier returns its … | kkd | ☐ |
| 88 | v2indexer | 0017 ⚠ | Bounds and limit map to corresponding criteria. Minimum round includes r and above and excludes below; maximum round includes below and r and excludes above. … | kkd | ☐ |
| 89 | v2indexer | 0018 ⚠ | Each supplied round bound, time bound and limit reaches its corresponding criterion. Round equality and the inside adjacent value remain eligible; the outside … | kkd | ☐ |
| 90 | v2indexer | 0019 ⚠ | The no-criteria search is accepted and matching data map to results. Each supplied criterion maps to its corresponding selection. Creator C retains only assets … | kkd | ☐ |
| 91 | v2indexer | 0020 ⚠ | The no-criteria branch is accepted. Each supplied limit, creator, name, unit name or identifier maps to its corresponding selection. Creator selection excludes other … | kkd | ☐ |
| 92 | v2indexer | 0021 ⚠ | A maps to application selection and results contain only A. C maps to creator selection and results contain only applications created by C. Matching applications map … | kkd | ☐ |
| 93 | v2indexer | 0022 ⚠ | The identifier branch maps A to application selection and retains only A. The creator branch maps C to creator selection and retains only applications created by C. … | kkd | ☐ |
| 94 | v2indexer | 0023 ⚠ | A maps to application selection. The result represents A's matching information rather than B's information. | kkd | ☐ |
| 95 | v2indexer | 0024 ⚠ | The step selects A in the retrieval operation and maps A's matching information to the returned lookup result. | kkd | ☐ |
| 96 | v2indexer | 0025 ⚠ | A and N propagate together as the joint box selection. The result maps the box selected by that pair and does not substitute the same-named box from B or another box … | kkd | ☐ |
| 97 | v2indexer | 0026 ⚠ | A and N propagate together as joint box selection. The matching box maps to the result. A box sharing only the application or only the name is not substituted. | kkd | ☐ |
| 98 | v2indexer | 0027 ⚠ | A maps to application scope and 2 to the result count constraint. Without a token, matching boxes map to results. K maps to continuation input and its returned … | kkd | ☐ |
| 99 | v2indexer | 0028 ⚠ | A maps to application scope and maximum 2 to the count constraint. Without a token, the step obtains matching boxes. With K, it propagates K and obtains continuation … | kkd | ☐ |
| 100 | v2indexer | 0029 ⚠ | A, 2, l, u, S and T map together to application scope, count constraint, inclusive round bounds, sender selection and transaction selection. K, when supplied, maps to … | kkd | ☐ |
| 101 | v2indexer | 0030 ⚠ | Every supplied value maps to its corresponding criterion and is preserved together with the others. Without a token, matching logs are obtained. With K, continuation … | kkd | ☐ |
| 102 | v2indexer | 0031 ⚠ | A, supplied X, 2 and supplied K map to account scope, asset selection, count constraint and continuation input. Each explicit include-all value propagates together … | kkd | ☐ |
| 103 | v2indexer | 0032 ⚠ | A maps to account scope, supplied X to asset selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates with … | kkd | ☐ |
| 104 | v2indexer | 0033 ⚠ | A maps to creator scope, supplied X to asset selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates with … | kkd | ☐ |
| 105 | v2indexer | 0034 ⚠ | A maps to creator scope. Supplied X, 2 and K map to asset selection, count constraint and continuation input. Each explicit include-all value propagates with every … | kkd | ☐ |
| 106 | v2indexer | 0035 ⚠ | A maps to account scope, supplied X to application selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates … | kkd | ☐ |
| 107 | v2indexer | 0036 ⚠ | A maps to account scope, supplied X to application selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates … | kkd | ☐ |
| 108 | v2indexer | 0037 ⚠ | A maps to creator scope, supplied X to application selection, 2 to count constraint and supplied K to continuation input. Each explicit include-all value propagates … | kkd | ☐ |
| 109 | v2indexer | 0038 ⚠ | A maps to creator scope. Supplied X, 2 and K map to application selection, count constraint and continuation input. Each explicit include-all value propagates with … | kkd | ☐ |

kkd = `khong_kiem_duoc`. ⚠ = ca gần ranh giới: có nói tới request hoặc tiêu chí truy vấn, nhưng không nêu đường dẫn, tên tham số hay chuỗi truy vấn.
