# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name async-compression
%global full_version 0.4.44
%global pkgname async-compression-0.4

Name:           rust-async-compression-0.4
Version:        0.4.44
Release:        %autorelease
Summary:        Rust crate "async-compression"
License:        MIT OR Apache-2.0
URL:            https://github.com/Nullus157/async-compression
#!RemoteAsset:  sha256:515a1f282e33d55983c499d7e9e87082e81cbc32974825bf9032f928392d5844
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(compression-codecs-0.4/default) >= 0.4.39
Requires:       crate(compression-core-0.4/default) >= 0.4.33
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "async-compression"

%package     -n %{name}+all
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "all"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/all-algorithms) = %{version}
Requires:       crate(%{pkgname}/all-implementations) = %{version}
Provides:       crate(%{pkgname}/all) = %{version}

%description -n %{name}+all
This metapackage enables feature "all" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+all-algorithms
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "all-algorithms"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/brotli) = %{version}
Requires:       crate(%{pkgname}/bzip2) = %{version}
Requires:       crate(%{pkgname}/deflate) = %{version}
Requires:       crate(%{pkgname}/deflate64) = %{version}
Requires:       crate(%{pkgname}/gzip) = %{version}
Requires:       crate(%{pkgname}/lz4) = %{version}
Requires:       crate(%{pkgname}/lzma) = %{version}
Requires:       crate(%{pkgname}/xz) = %{version}
Requires:       crate(%{pkgname}/xz-parallel) = %{version}
Requires:       crate(%{pkgname}/zlib) = %{version}
Requires:       crate(%{pkgname}/zstd) = %{version}
Provides:       crate(%{pkgname}/all-algorithms) = %{version}

%description -n %{name}+all-algorithms
This metapackage enables feature "all-algorithms" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+all-implementations
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "all-implementations"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/futures-io) = %{version}
Requires:       crate(%{pkgname}/tokio) = %{version}
Provides:       crate(%{pkgname}/all-implementations) = %{version}

%description -n %{name}+all-implementations
This metapackage enables feature "all-implementations" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+brotli
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "brotli"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(compression-codecs-0.4/brotli) >= 0.4.39
Provides:       crate(%{pkgname}/brotli) = %{version}

%description -n %{name}+brotli
This metapackage enables feature "brotli" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+bzip2
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "bzip2"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(compression-codecs-0.4/bzip2) >= 0.4.39
Provides:       crate(%{pkgname}/bzip2) = %{version}

%description -n %{name}+bzip2
This metapackage enables feature "bzip2" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+deflate
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "deflate"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(compression-codecs-0.4/deflate) >= 0.4.39
Provides:       crate(%{pkgname}/deflate) = %{version}

%description -n %{name}+deflate
This metapackage enables feature "deflate" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+deflate64
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "deflate64"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(compression-codecs-0.4/deflate64) >= 0.4.39
Provides:       crate(%{pkgname}/deflate64) = %{version}

%description -n %{name}+deflate64
This metapackage enables feature "deflate64" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures-io
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "futures-io"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-io-0.3/std) >= 0.3.0
Provides:       crate(%{pkgname}/futures-io) = %{version}

%description -n %{name}+futures-io
This metapackage enables feature "futures-io" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gzip
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "gzip"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(compression-codecs-0.4/gzip) >= 0.4.39
Provides:       crate(%{pkgname}/gzip) = %{version}

%description -n %{name}+gzip
This metapackage enables feature "gzip" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+lz4
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "lz4"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(compression-codecs-0.4/lz4) >= 0.4.39
Provides:       crate(%{pkgname}/lz4) = %{version}

%description -n %{name}+lz4
This metapackage enables feature "lz4" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+lzma
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "lzma"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(compression-codecs-0.4/lzma) >= 0.4.39
Provides:       crate(%{pkgname}/lzma) = %{version}

%description -n %{name}+lzma
This metapackage enables feature "lzma" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tokio
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1) >= 1.24.2
Provides:       crate(%{pkgname}/tokio) = %{version}

%description -n %{name}+tokio
This metapackage enables feature "tokio" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+xz
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "xz"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/lzma) = %{version}
Requires:       crate(compression-codecs-0.4/xz) >= 0.4.39
Provides:       crate(%{pkgname}/xz) = %{version}

%description -n %{name}+xz
This metapackage enables feature "xz" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+xz-parallel
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "xz-parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/xz) = %{version}
Requires:       crate(compression-codecs-0.4/xz-parallel) >= 0.4.39
Provides:       crate(%{pkgname}/xz-parallel) = %{version}

%description -n %{name}+xz-parallel
This metapackage enables feature "xz-parallel" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+xz2
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "xz2"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/xz) = %{version}
Requires:       crate(compression-codecs-0.4/xz2) >= 0.4.39
Provides:       crate(%{pkgname}/xz2) = %{version}

%description -n %{name}+xz2
This metapackage enables feature "xz2" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zlib
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "zlib"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(compression-codecs-0.4/zlib) >= 0.4.39
Provides:       crate(%{pkgname}/zlib) = %{version}

%description -n %{name}+zlib
This metapackage enables feature "zlib" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zstd
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "zstd"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(compression-codecs-0.4/zstd) >= 0.4.39
Provides:       crate(%{pkgname}/zstd) = %{version}

%description -n %{name}+zstd
This metapackage enables feature "zstd" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zstdmt
Summary:        Adaptors between compression crates and Rust's modern asynchronous IO types - feature "zstdmt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/zstd) = %{version}
Requires:       crate(compression-codecs-0.4/zstdmt) >= 0.4.39
Provides:       crate(%{pkgname}/zstdmt) = %{version}

%description -n %{name}+zstdmt
This metapackage enables feature "zstdmt" for the Rust async-compression crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
