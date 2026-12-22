# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cached
%global full_version 0.56.0
%global pkgname cached-0.56

Name:           rust-cached-0.56
Version:        0.56.0
Release:        %autorelease
Summary:        Rust crate "cached"
License:        MIT
URL:            https://github.com/jaemk/cached
#!RemoteAsset:  sha256:801927ee168e17809ab8901d9f01f700cd7d8d6a6527997fee44e4b0327a253c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(hashbrown-0.15/inline-more) >= 0.15.0
Requires:       crate(once-cell-1/default) >= 1.0.0
Requires:       crate(thiserror-2/default) >= 2.0.0
Requires:       crate(web-time-1/default) >= 1.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/wasm) = %{version}

%description
Source code for takopackized Rust crate "cached"

%package     -n %{name}+ahash
Summary:        Generic cache implementations and simplified function memoization - feature "ahash"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ahash-0.8) >= 0.8.0
Requires:       crate(hashbrown-0.15/default) >= 0.15.0
Requires:       crate(hashbrown-0.15/inline-more) >= 0.15.0
Provides:       crate(%{pkgname}/ahash) = %{version}

%description -n %{name}+ahash
This metapackage enables feature "ahash" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async
Summary:        Generic cache implementations and simplified function memoization - feature "async"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/async-trait) = %{version}
Requires:       crate(%{pkgname}/futures) = %{version}
Requires:       crate(%{pkgname}/tokio) = %{version}
Provides:       crate(%{pkgname}/async) = %{version}

%description -n %{name}+async
This metapackage enables feature "async" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-trait
Summary:        Generic cache implementations and simplified function memoization - feature "async-trait"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-trait-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/async-trait) = %{version}

%description -n %{name}+async-trait
This metapackage enables feature "async-trait" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-tokio-rt-multi-thread
Summary:        Generic cache implementations and simplified function memoization - feature "async_tokio_rt_multi_thread"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/async) = %{version}
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/parking-lot) >= 1.0.0
Requires:       crate(tokio-1/rt-multi-thread) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Provides:       crate(%{pkgname}/async-tokio-rt-multi-thread) = %{version}

%description -n %{name}+async-tokio-rt-multi-thread
This metapackage enables feature "async_tokio_rt_multi_thread" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cached-proc-macro
Summary:        Generic cache implementations and simplified function memoization - feature "cached_proc_macro"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cached-proc-macro-0.25/default) >= 0.25.0
Provides:       crate(%{pkgname}/cached-proc-macro) = %{version}

%description -n %{name}+cached-proc-macro
This metapackage enables feature "cached_proc_macro" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cached-proc-macro-types
Summary:        Generic cache implementations and simplified function memoization - feature "cached_proc_macro_types"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cached-proc-macro-types-0.1/default) >= 0.1.1
Provides:       crate(%{pkgname}/cached-proc-macro-types) = %{version}

%description -n %{name}+cached-proc-macro-types
This metapackage enables feature "cached_proc_macro_types" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Generic cache implementations and simplified function memoization - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/ahash) = %{version}
Requires:       crate(%{pkgname}/proc-macro) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+directories
Summary:        Generic cache implementations and simplified function memoization - feature "directories"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(directories-6/default) >= 6.0.0
Provides:       crate(%{pkgname}/directories) = %{version}

%description -n %{name}+directories
This metapackage enables feature "directories" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+disk-store
Summary:        Generic cache implementations and simplified function memoization - feature "disk_store"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/directories) = %{version}
Requires:       crate(%{pkgname}/rmp-serde) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/sled) = %{version}
Provides:       crate(%{pkgname}/disk-store) = %{version}

%description -n %{name}+disk-store
This metapackage enables feature "disk_store" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures
Summary:        Generic cache implementations and simplified function memoization - feature "futures"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-0.3) >= 0.3.0
Provides:       crate(%{pkgname}/futures) = %{version}

%description -n %{name}+futures
This metapackage enables feature "futures" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+proc-macro
Summary:        Generic cache implementations and simplified function memoization - feature "proc_macro"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/cached-proc-macro) = %{version}
Requires:       crate(%{pkgname}/cached-proc-macro-types) = %{version}
Provides:       crate(%{pkgname}/proc-macro) = %{version}

%description -n %{name}+proc-macro
This metapackage enables feature "proc_macro" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+r2d2
Summary:        Generic cache implementations and simplified function memoization - feature "r2d2"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(r2d2-0.8/default) >= 0.8.0
Provides:       crate(%{pkgname}/r2d2) = %{version}

%description -n %{name}+r2d2
This metapackage enables feature "r2d2" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+redis
Summary:        Generic cache implementations and simplified function memoization - feature "redis"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(redis-0.32/default) >= 0.32.0
Requires:       crate(redis-0.32/r2d2) >= 0.32.0
Provides:       crate(%{pkgname}/redis) = %{version}

%description -n %{name}+redis
This metapackage enables feature "redis" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+redis-ahash
Summary:        Generic cache implementations and simplified function memoization - feature "redis_ahash"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/redis-store) = %{version}
Requires:       crate(redis-0.32/ahash) >= 0.32.0
Requires:       crate(redis-0.32/r2d2) >= 0.32.0
Provides:       crate(%{pkgname}/redis-ahash) = %{version}

%description -n %{name}+redis-ahash
This metapackage enables feature "redis_ahash" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+redis-async-std
Summary:        Generic cache implementations and simplified function memoization - feature "redis_async_std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/async) = %{version}
Requires:       crate(%{pkgname}/redis-store) = %{version}
Requires:       crate(redis-0.32/aio) >= 0.32.0
Requires:       crate(redis-0.32/async-std-comp) >= 0.32.0
Requires:       crate(redis-0.32/async-std-tls-comp) >= 0.32.0
Requires:       crate(redis-0.32/r2d2) >= 0.32.0
Requires:       crate(redis-0.32/tls) >= 0.32.0
Provides:       crate(%{pkgname}/redis-async-std) = %{version}

%description -n %{name}+redis-async-std
This metapackage enables feature "redis_async_std" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+redis-connection-manager
Summary:        Generic cache implementations and simplified function memoization - feature "redis_connection_manager"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/redis-store) = %{version}
Requires:       crate(redis-0.32/connection-manager) >= 0.32.0
Requires:       crate(redis-0.32/r2d2) >= 0.32.0
Provides:       crate(%{pkgname}/redis-connection-manager) = %{version}

%description -n %{name}+redis-connection-manager
This metapackage enables feature "redis_connection_manager" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+redis-store
Summary:        Generic cache implementations and simplified function memoization - feature "redis_store"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/r2d2) = %{version}
Requires:       crate(%{pkgname}/redis) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/serde-json) = %{version}
Provides:       crate(%{pkgname}/redis-store) = %{version}

%description -n %{name}+redis-store
This metapackage enables feature "redis_store" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+redis-tokio
Summary:        Generic cache implementations and simplified function memoization - feature "redis_tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/async) = %{version}
Requires:       crate(%{pkgname}/redis-store) = %{version}
Requires:       crate(redis-0.32/aio) >= 0.32.0
Requires:       crate(redis-0.32/r2d2) >= 0.32.0
Requires:       crate(redis-0.32/tls) >= 0.32.0
Requires:       crate(redis-0.32/tokio-comp) >= 0.32.0
Requires:       crate(redis-0.32/tokio-native-tls-comp) >= 0.32.0
Provides:       crate(%{pkgname}/redis-tokio) = %{version}

%description -n %{name}+redis-tokio
This metapackage enables feature "redis_tokio" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rmp-serde
Summary:        Generic cache implementations and simplified function memoization - feature "rmp-serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rmp-serde-1/default) >= 1.1.0
Provides:       crate(%{pkgname}/rmp-serde) = %{version}

%description -n %{name}+rmp-serde
This metapackage enables feature "rmp-serde" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Generic cache implementations and simplified function memoization - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-json
Summary:        Generic cache implementations and simplified function memoization - feature "serde_json"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-json-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde-json) = %{version}

%description -n %{name}+serde-json
This metapackage enables feature "serde_json" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sled
Summary:        Generic cache implementations and simplified function memoization - feature "sled"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sled-0.34/default) >= 0.34.0
Provides:       crate(%{pkgname}/sled) = %{version}

%description -n %{name}+sled
This metapackage enables feature "sled" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tokio
Summary:        Generic cache implementations and simplified function memoization - feature "tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/default) >= 1.0.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/parking-lot) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Provides:       crate(%{pkgname}/tokio) = %{version}

%description -n %{name}+tokio
This metapackage enables feature "tokio" for the Rust cached crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
